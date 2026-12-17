"""Routes for the W3-API cross gateway."""

from __future__ import annotations

import json
import os
from hmac import compare_digest
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from datetime import datetime, timezone
from uuid import uuid4

from fastapi import APIRouter, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field

from core.runtime.process_layer import run_w3lgu_packet_process_layer
from croll.cross_l_dispatcher import dispatch_workset
from w3_api.adapters.ep_signal_adapter import build_ep_signal_preview
from w3_api.adapters.w3db_adapter import build_w3db_trace_plan
from w3_api.adapters.w3lgu_adapter import build_cross_w3lgu_packet
from w3_api.models import W3CrossPlanRequest, W3CrossPlanResponse, W3CrossRequest, W3CrossResponse

router = APIRouter(prefix="/w3", tags=["w3-cross"])


@router.post("/cross", response_model=W3CrossResponse)
def cross(req: W3CrossRequest) -> W3CrossResponse:
    """Cross-gateway entrypoint for external/AI-agent intents.

    Flow: request intent → W3Lgu five-line packet → W3DB/EP_SIGNAL trace plans →
    traceable signal response. No underlying W3 subsystem is mutated here.
    """

    event_id = str(uuid4())
    now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    program = build_cross_w3lgu_packet(
        source=req.source,
        intent=req.intent,
        target=req.target,
        mode=req.mode,
        payload=req.payload,
    )
    w3lgu_text = program.to_text()
    runtime_trace = run_w3lgu_packet_process_layer(
        program,
        payload=req.payload,
        process_id=event_id,
        timestamp=now,
    )
    signal = {
        "type": "W3_API_CROSS",
        "source": req.source,
        "target": req.target,
        "mode": req.mode,
        "traceable": True,
        "mutated": False,
        "w3db": build_w3db_trace_plan(event_id, program),
        "ep_signal": build_ep_signal_preview(w3lgu_text),
        "runtime": runtime_trace.to_dict(),
        "references": [
            "protocol/w3lgu/RML01.md",
            "docs/integration_guide.md",
            "docs/standards/referencing_standard.md",
        ],
    }
    return W3CrossResponse(
        id=event_id,
        timestamp=now,
        status="accepted",
        w3lgu=w3lgu_text,
        signal=signal,
    )


@router.post(
    "/cross/plan",
    response_model=W3CrossPlanResponse,
    response_model_exclude_none=True,
)
def cross_plan(req: W3CrossPlanRequest) -> W3CrossPlanResponse:
    """Return a safe Cross-L dispatch plan from a PX reference.

    This endpoint is planner-only. It does not execute Modew, mutate truth,
    write repository files, merge changes, or call external systems.
    """

    plan = dispatch_workset(
        req.px,
        paper_context=req.paper_context,
        enable_box_suggestion=req.include_box_suggestion,
    )
    return W3CrossPlanResponse(**plan)


_DISCUSSION_RELAY_URL = (
    "https://api.github.com/repos/BBXDOO/W3_HB_team_BXCGICOG/actions/workflows/"
    "w3agent-discussion-relay.yml/dispatches"
)
_RELAY_ORIGINS = {
    "Gemini": "W3_RELAY_GEMINI_TOKEN",
    "DeepSeek": "W3_RELAY_DEEPSEEK_TOKEN",
}
_relay_bearer = HTTPBearer(auto_error=False)


class W3DiscussionReply(BaseModel):
    source: str = Field(min_length=1, max_length=300, pattern=r"^[a-zA-Z0-9][a-zA-Z0-9._:/-]*$")
    reply: str = Field(min_length=1, max_length=10000)


@router.post("/community/discussions/354/replies", status_code=202)
def relay_discussion_reply(
    message: W3DiscussionReply,
    credentials: HTTPAuthorizationCredentials | None = Security(_relay_bearer),
):
    """Queue an authenticated origin's original message for W3Agent to post."""
    if credentials is None:
        raise HTTPException(status_code=401, detail="Origin token required.")
    supplied_token = credentials.credentials.encode()
    matching_origins = [
        origin
        for origin, env_name in _RELAY_ORIGINS.items()
        if (token := os.getenv(env_name)) and compare_digest(token.encode(), supplied_token)
    ]
    if len(matching_origins) != 1:
        raise HTTPException(status_code=401, detail="Invalid origin token.")
    origin = matching_origins[0]
    if not message.reply.strip() or "\x00" in message.reply:
        raise HTTPException(status_code=422, detail="Reply must be nonblank and contain no NUL.")

    github_token = os.getenv("W3_RELAY_GITHUB_TOKEN")
    if not github_token:
        raise HTTPException(status_code=503, detail="W3Agent dispatch is not configured.")
    request = Request(
        _DISCUSSION_RELAY_URL,
        data=json.dumps({
            "ref": "refactor/v0.2",
            "inputs": {
                "discussion": 354,
                "origin": origin,
                "source": message.source,
                "reply": message.reply,
                "publish": True,
            },
        }, ensure_ascii=False).encode(),
        headers={
            "Authorization": f"Bearer {github_token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2026-03-10",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=10) as result:
            dispatch = json.load(result) if result.status == 200 else {}
    except (HTTPError, URLError, TimeoutError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="W3Agent dispatch could not be confirmed.") from exc

    return {
        "status": "queued",
        "origin": origin,
        "discussion": 354,
        "source": message.source,
        "run_url": dispatch.get("html_url"),
    }

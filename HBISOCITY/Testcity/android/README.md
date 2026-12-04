Name : HBISOCITY Android Testcity
AM Ⅲ - BUILD : Android local repository city
Log time : 2026-12-04 ; ID : TESTCITY-ANDROID-004
≡ Cr1ra - RAMS

## Body
Native Android WebView shell for existing Testcity. Java 17, AGP 8.7.3, SDK 35. Only localhost:8790 is loaded internally; source links open external browser. No JavaScript bridge, file access, credentials or repo writes. Requires Termux backend. No code copied from other apps; Workbench Android probe README consulted, not executed.

## Movement
- [Build configuration](app/build.gradle)
- [Backend](../serve.py)
- [Usage](../docs/ANDROID.md)
- [Workbench](../../../w3_tool_store/agent_workbench/README.md)

OWNER : BBX19
MAKER : ChatGPT

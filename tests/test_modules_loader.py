import json
from pathlib import Path

from core.modules_loader import router


def test_modules_loader_uses_canonical_registry():
    registry = json.loads(Path("modules/registry.json").read_text(encoding="utf-8"))

    assert router.REGISTRY_FILE == Path("modules/registry.json").resolve()
    assert router.load_registry() == registry["routing"]


def test_modules_loader_has_every_routed_manifest_and_runtime_profile():
    for module_name in set(router.load_registry().values()):
        assert Path(f"modules/{module_name}/module.json").is_file()
        assert Path(f"core/identity/profiles/{module_name}.idp.json").is_file()


def test_router_names_manifest_as_manifest():
    routed = router.route_task("implementation")

    assert routed["manifest"] == router.load_manifest(routed["assigned_module"])
    assert routed["identity"] == routed["manifest"]


def test_legacy_loader_directories_are_retired():
    assert not Path("core/module-loader").exists()
    assert not (Path("core") / ("module" + "_loader")).exists()


def test_w3db_service_registration_and_diagnostic(capsys):
    from importlib import import_module

    from src.w3db.__main__ import main

    service = router.load_service("W3DB")
    assert callable(import_module(service["python_module"]).append_envelope_to_w3db)
    assert "W3DB" not in router.load_registry().values()
    assert main() == 0
    result = json.loads(capsys.readouterr().out)
    assert result["replay"] == "already_appended"
    assert result["records"] == {"xiz": 1, "tuf": 1, "fbd": 1, "whb": 1, "prx": 1}

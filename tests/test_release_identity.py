import importlib.util
import json
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_release_contract():
    from stratigraphic_amenity import __version__

    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]

    assert metadata["name"] == "stratigraphic-amenity"
    assert metadata["version"] == "0.1.0"
    assert metadata["requires-python"] == ">=3.11,<3.12"
    assert metadata["scripts"] == {
        "stratigraphic-amenity": "stratigraphic_amenity.mcp.server:main",
        "stratigraphic-amenity-assets": "stratigraphic_amenity.asset_installer:main",
        "stratigraphic-amenity-mcp": "stratigraphic_amenity.mcp.server:main",
    }
    assert importlib.util.find_spec("stratigraphic_amenity") is not None
    assert importlib.util.find_spec("peace_tool_pool") is None
    assert __version__ == metadata["version"]
    detectors = metadata["optional-dependencies"]["detectors"]

    assert "opencv-python-headless==4.10.0.84" in detectors
    assert "py-cpuinfo==9.0.0" in detectors
    assert "opencv-python==4.10.0.84" not in detectors


def test_sdist_allowlist_tracks_the_working_tree():
    """Deleting a source file must also retire its release allowlist entry.

    scripts/check_distribution.py compares a built sdist against this allowlist, so
    stale entries only surfaced in the CI package job, one step before publishing.
    Checking the paths that come straight from the tree catches the drift in pytest.
    """

    tracked_roots = ("assets/", "docs/", "examples/", "src/", "tests/")
    allowlist = [
        line
        for line in (ROOT / "release" / "sdist-files.txt").read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    missing = sorted(
        entry
        for entry in allowlist
        if entry.startswith(tracked_roots) and not (ROOT / entry).is_file()
    )

    assert missing == [], f"release/sdist-files.txt lists deleted files: {missing}"


def test_mcp_registry_server_json_matches_release():
    """server.json is published to the MCP Registry by the release workflow.

    The registry rejects a mismatched name or a README without the mcp-name marker, and a stale
    version would point registry clients at the wrong PyPI release.
    """

    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
    version = metadata["version"]

    assert server["name"] == "io.github.EigenformAI/stratigraphic-amenity"
    assert server["version"] == version
    assert len(server["description"]) <= 100
    (package,) = server["packages"]
    assert package["registryType"] == "pypi"
    assert package["identifier"] == metadata["name"]
    assert package["version"] == version
    runtime_arguments = {argument["name"]: argument["value"] for argument in package["runtimeArguments"]}
    assert runtime_arguments["--with"] == f"stratigraphic-amenity[mcp,geo]=={version}"
    # uvx ignores the requires-python upper bound and would pick the newest interpreter,
    # where the pinned numpy and pillow have no wheels.
    assert metadata["requires-python"] == ">=3.11,<3.12"
    assert runtime_arguments["--python"] == "3.11"
    assert metadata["scripts"][package["identifier"]] == "stratigraphic_amenity.mcp.server:main"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"<!-- mcp-name: {server['name']} -->" in readme

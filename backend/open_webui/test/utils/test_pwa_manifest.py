import json
from pathlib import Path
from struct import unpack

from open_webui.utils.pwa import build_default_pwa_manifest

REPO_ROOT = Path(__file__).resolve().parents[4]


def png_size(path: Path) -> tuple[int, int]:
    with path.open('rb') as file:
        signature = file.read(24)

    assert signature[:8] == b'\x89PNG\r\n\x1a\n'
    return unpack('>II', signature[16:24])


def assert_manifest_is_android_installable(manifest: dict):
    assert manifest['display'] == 'standalone'
    assert manifest['id'] == '/'
    assert manifest['start_url'] == '/'
    assert manifest['scope'] == '/'
    assert manifest['background_color'] == '#343541'
    assert manifest['theme_color'] == '#171717'

    icon_entries = {(icon['sizes'], icon['purpose']): icon for icon in manifest['icons']}
    assert icon_entries[('192x192', 'any')]['src'] == '/static/web-app-manifest-192x192.png'
    assert icon_entries[('512x512', 'any')]['src'] == '/static/web-app-manifest-512x512.png'
    assert icon_entries[('512x512', 'maskable')]['src'] == '/static/web-app-manifest-512x512.png'
    assert all(icon['type'] == 'image/png' for icon in manifest['icons'])


def test_default_manifest_includes_android_installable_icons():
    manifest = build_default_pwa_manifest('Open WebUI')

    assert manifest['name'] == 'Open WebUI'
    assert manifest['short_name'] == 'Open WebUI'
    assert_manifest_is_android_installable(manifest)


def test_default_manifest_icons_exist_with_declared_png_dimensions():
    manifest = build_default_pwa_manifest('Open WebUI')

    for icon in manifest['icons']:
        path = REPO_ROOT / 'backend' / 'open_webui' / icon['src'].lstrip('/')
        expected_size = tuple(int(dimension) for dimension in icon['sizes'].split('x'))

        assert path.exists()
        assert png_size(path) == expected_size


def test_backend_static_site_webmanifest_matches_installable_icon_contract():
    manifest_path = REPO_ROOT / 'backend' / 'open_webui' / 'static' / 'site.webmanifest'
    manifest = json.loads(manifest_path.read_text())

    assert_manifest_is_android_installable(manifest)


def test_frontend_static_site_webmanifest_matches_installable_icon_contract():
    manifest_path = REPO_ROOT / 'static' / 'static' / 'site.webmanifest'
    manifest = json.loads(manifest_path.read_text())

    assert_manifest_is_android_installable(manifest)


def test_default_manifest_keeps_share_target():
    manifest = build_default_pwa_manifest('Open WebUI')

    assert manifest['share_target'] == {
        'action': '/',
        'method': 'GET',
        'params': {'text': 'shared'},
    }

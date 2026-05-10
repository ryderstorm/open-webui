def build_default_pwa_manifest(webui_name: str) -> dict:
    return {
        'name': webui_name,
        'short_name': webui_name,
        'description': (
            f'{webui_name} is an open, extensible, user-friendly interface for AI that adapts to your workflow.'
        ),
        'id': '/',
        'start_url': '/',
        'scope': '/',
        'display': 'standalone',
        'background_color': '#343541',
        'theme_color': '#171717',
        'icons': [
            {
                'src': '/static/web-app-manifest-192x192.png',
                'type': 'image/png',
                'sizes': '192x192',
                'purpose': 'any',
            },
            {
                'src': '/static/web-app-manifest-512x512.png',
                'type': 'image/png',
                'sizes': '512x512',
                'purpose': 'any',
            },
            {
                'src': '/static/web-app-manifest-512x512.png',
                'type': 'image/png',
                'sizes': '512x512',
                'purpose': 'maskable',
            },
        ],
        'share_target': {
            'action': '/',
            'method': 'GET',
            'params': {'text': 'shared'},
        },
    }

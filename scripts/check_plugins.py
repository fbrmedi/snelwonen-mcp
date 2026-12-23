#!/usr/bin/env python3
"""Validate plugin metadata, marketplace paths and packaged assets."""
import json
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://app.snelwonen.nl/wp-json/snelwonen/v1/mcp'


def load(path):
    return json.loads((ROOT / path).read_text())


def require(value, message):
    if not value:
        raise RuntimeError(message)


def main():
    for platform, manifest_dir in [('openai', '.codex-plugin'), ('claude', '.claude-plugin')]:
        plugin = ROOT / 'plugins' / platform / 'snelwonen'
        manifest = json.loads((plugin / manifest_dir / 'plugin.json').read_text())
        require(manifest['name'] == 'snelwonen' and manifest['version'] == '1.0.1', 'Wrong identity')
        require(manifest.get('license') == 'MIT', 'License missing')
        require((plugin / 'LICENSE').read_text() == (ROOT / 'LICENSE').read_text(), 'Packaged license differs')
        servers = json.loads((plugin / '.mcp.json').read_text())['mcpServers']
        require(list(servers) == ['snelwonen'] and servers['snelwonen']['url'] == URL, 'Wrong server')
        require(not servers['snelwonen'].get('headers'), 'Unexpected fixed credentials')
        for path in plugin.rglob('*'):
            require(not path.is_symlink(), 'Symlinks cannot be packaged')
        if platform == 'openai':
            require(servers['snelwonen']['extensions']['com.openai']['auth']['type'] == 'none', 'Auth missing')
            require(manifest['mcpServers'] == './.mcp.json', 'MCP component path missing')
            ui = manifest['interface']
            for field, limit in [('displayName', 30), ('shortDescription', 30), ('longDescription', 4000), ('developerName', 80)]:
                require(0 < len(ui[field]) <= limit, f'Invalid {field}')
            for field in ['websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL']:
                url = urlsplit(ui[field])
                require(url.scheme == 'https' and url.hostname and not url.username, f'Invalid {field}')
            for field in ['logo', 'composerIcon']:
                image = plugin / ui[field]
                require(image.is_file(), f'Missing {field}')
                root = ET.parse(image).getroot()
                bounds = list(map(float, root.attrib['viewBox'].split()))
                require(bounds[2] == bounds[3] and bounds[2] >= 48, 'Icon must be square and >=48')
            review = manifest['extensions']['com.openai']['review']['test_cases']
            require(len(review['positive']) == 5 and len(review['negative']) == 3, 'Review case counts')
            require(review == load('submission/test-cases.json'), 'Review cases differ')
            for case in review['positive']:
                require(all(case.get(k) for k in ['description', 'prompt', 'tools_triggered', 'expected_behavior']), 'Incomplete case')
    for relative, platform in [('.agents/plugins/marketplace.json', 'openai'), ('.claude-plugin/marketplace.json', 'claude')]:
        catalog = load(relative)
        require(catalog['name'] == 'snelwonen', 'Marketplace name differs')
        entry = catalog['plugins'][0]
        source = entry['source'] if isinstance(entry['source'], str) else entry['source']['path']
        require(source == f'./plugins/{platform}/snelwonen', 'Wrong marketplace plugin path')
    print('PASS OpenAI/Claude plugin manifests, auth, review cases, icon and marketplaces')


if __name__ == '__main__':
    main()

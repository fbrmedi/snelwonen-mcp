#!/usr/bin/env python3
"""Exercise the tool-level behaviours supporting directory review cases."""
from check import call, require, TOOLS


def main():
    counter = 0

    def invoke(name, arguments):
        nonlocal counter
        counter += 1
        return call('tools/call', {'name': name, 'arguments': arguments}, counter)

    discovered = call('tools/list', {}, 100)['tools']
    require({t['name'] for t in discovered} == TOOLS, 'Unexpected tool set')
    for tool in discovered:
        require(tool['annotations']['readOnlyHint'] is True, 'Tool must be read-only')
    print('PASS only the three read-only search/detail/filter tools are exposed')

    filters = invoke('list_cities_and_filters', {'city': 'utrecht'})
    require(not filters.get('isError'), 'Filter discovery failed')
    require('types' in filters['structuredContent'], 'Missing filter types')
    print('PASS Utrecht filter discovery')

    search = invoke('search_listings', {'city': 'utrecht', 'price_max': 1200, 'limit': 3})
    require(not search.get('isError'), 'Rent-capped search failed')
    matches = search['structuredContent']['listings']
    require(len(matches) <= 3, 'Result limit exceeded')
    require(all(x['price_eur_per_month'] is not None and x['price_eur_per_month'] <= 1200 for x in matches), 'Rent filter failed')
    print('PASS rent-capped search')

    typed = invoke('search_listings', {'city': 'rotterdam', 'types': ['appartement'], 'm2_min': 50, 'sort': 'price_asc', 'limit': 3})
    require(not typed.get('isError'), 'Type/area search failed')
    rows = typed['structuredContent']['listings']
    require(all(x['type'] == 'appartement' and x['area_m2'] is not None and x['area_m2'] >= 50 for x in rows), 'Type/area filter failed')
    prices = [x['price_eur_per_month'] for x in rows if x['price_eur_per_month'] is not None]
    require(prices == sorted(prices), 'Price ordering failed')
    print('PASS apartment, area and ascending rent filters')

    require(matches, 'Need one live result for detail verification')
    detail = invoke('get_listing', {'id': matches[0]['id']})
    require(not detail.get('isError'), 'Listing became unavailable or detail failed')
    item = detail['structuredContent']['listing']
    require(item['id'] == matches[0]['id'], 'Wrong listing ID')
    require('geo_street' not in item and 'phone' not in item and 'email' not in item, 'Unexpected fields')
    require(item['url'].startswith('https://app.snelwonen.nl/'), 'Original advertiser link exposed')
    print('PASS detail lookup and listing-link projection')

    empty = invoke('search_listings', {'city': 'zzzz-geen-bestaande-stad-zzzz', 'limit': 1})
    require(not empty.get('isError') and empty['structuredContent']['listings'] == [], 'Empty case failed')
    print('PASS empty result handling')

    for tool, args in [('search_listings', {'limit': 500}), ('get_listing', {'id': 'invalid'}), ('search_listings', {'price_min': 1000, 'price_max': 500})]:
        require(invoke(tool, args).get('isError') is True, 'Invalid input should fail')
    print('PASS excessive limit, malformed ID and reversed rent range errors')
    print('Assistant refusal wording and ChatGPT/mobile rendering require provider UI acceptance')


if __name__ == '__main__':
    main()

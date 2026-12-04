# approval test to verify that the search.json file is generated correctly
from pathlib import Path
import json
from approvaltests import verify_as_json

from built_site import SITE

# go in to the built site and read search.json and approve it
def test_search_json():
    path = SITE / 'search.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    data = sorted(data, key=lambda x: x.get('url'))
    verify_as_json(data)
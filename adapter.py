import json,sys
from calc import value
print(json.dumps(value(json.load(sys.stdin))))

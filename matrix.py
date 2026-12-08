import itertools,json
matrix=[{'browser':b,'os':o,'version':v} for b,o,v in itertools.product(['Chrome','Firefox','Edge','Safari'],['Windows','macOS'],['latest','latest-1','latest-2']) if not (b=='Safari' and o=='Windows')][:20]
print(json.dumps(matrix,indent=2))

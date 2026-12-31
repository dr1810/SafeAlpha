def aggregate_trades(lst):
    agg = {}
    for i in lst:
        if i[0] not in agg:
            agg[i[0]] = i[1]
        else:
            agg[i[0]] += i[1]
    return agg

trades = [
    ("oil", 100),
    ("gold", 50),
    ("oil", 200),
    ("silver", 75),
    ("gold", 150),
    ("oil", 50)
]

empty = {}
final = aggregate_trades(trades)
empty_final = aggregate_trades(empty)
print(final)
print(empty_final)
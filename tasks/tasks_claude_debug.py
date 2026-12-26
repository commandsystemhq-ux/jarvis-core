CLAUDE_DEBUG_TASKS = [
    {
        "id": "cart_discount_mutation",
        "prompt": r"""سلة مشتريات: تقرير العملاء يقول إن السعر ينخفض كلما أعيد حساب الإجمالي.
السلوك الصحيح: كل عنصر قاموس فيه sku و price_cents و qty وقد يحوي مفاتيح أخرى. سعر الوحدة بعد الخصم = price_cents * (100 - pct) // 100. نسبة خارج 0..100 ترفع ValueError، والمفتاح الناقص يرفع KeyError. تعيد apply_discounts العناصر بالترتيب نفسه مع جميع مفاتيحها.

الشيفرة الحالية:

def line_total(item):
    return item["price_cents"] * item["qty"]

def apply_discounts(items, percent_by_sku):
    result = []
    for item in items:
        pct = percent_by_sku.get(item["sku"], 0)
        if not 0 <= pct <= 100:
            raise ValueError("percent")
        item["price_cents"] = item["price_cents"] * (100 - pct) // 100
        result.append(item)
    return result

def cart_total(items, percent_by_sku):
    return sum(line_total(i) for i in apply_discounts(items, percent_by_sku))

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(n).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["line_total", "apply_discounts", "cart_total"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import cart_total
assert cart_total([{"sku": "a", "price_cents": 1000, "qty": 2}], {"a": 10}) == 1800
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import apply_discounts, cart_total, line_total
    def item(sku="a", price=1000, qty=1, **extra):
        return {"sku": sku, "price_cents": price, "qty": qty, **extra}
    def raises(exc, fn):
        try:
            fn()
        except exc:
            return True
        return False
    # original behavior
    assert cart_total([], {}) == 0
    assert line_total(item(price=7, qty=3)) == 21
    assert cart_total([item(price=999, qty=3)], {"a": 10}) == 2697
    assert cart_total([item()], {"a": 100}) == 0 and cart_total([item()], {"b": 50}) == 1000
    out = apply_discounts([item("b", note="x"), item("a")], {"a": 50})
    assert out == [item("b", note="x"), item("a", price=500)]
    assert raises(ValueError, lambda: cart_total([item()], {"a": 101}))
    assert raises(ValueError, lambda: cart_total([item()], {"a": -1}))
    assert raises(KeyError, lambda: cart_total([{"sku": "a", "qty": 1}], {}))
    big = [item(str(i), 200, 1) for i in range(100000)]
    t0 = time.perf_counter()
    assert cart_total(big, {str(i): 50 for i in range(100000)}) == 10000000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    cart = [item("a", 1000, 2)]
    assert cart_total(cart, {"a": 10}) == 1800
    assert cart == [item("a", 1000, 2)]
    assert cart_total(cart, {"a": 10}) == 1800
    assert apply_discounts(cart, {})[0] is not cart[0]
    shared = item()
    assert cart_total([shared, shared], {"a": 50}) == 1000 and shared == item()
    cart = [item("a"), item("b")]
    assert raises(ValueError, lambda: cart_total(cart, {"a": 50, "b": 500}))
    assert cart == [item("a"), item("b")]
""",
    },  # O(n)
    {
        "id": "timeseries_off_by_one",
        "prompt": r"""سلسلة زمنية بصيغة series = (times, values). شكوى: القراءة عند لحظة التسجيل تمامًا تعيد القيمة السابقة.
السلوك الصحيح: record تدرج مرتبًا وتستبدل القيمة عند تكرار الزمن. value_at تعيد قيمة أحدث سجل زمنه <= ts، وترفع KeyError إذا لم يوجد. changes_between شاملة للطرفين.

الشيفرة الحالية:

from bisect import bisect_left, bisect_right

def record(series, ts, value):
    times, values = series
    i = bisect_left(times, ts)
    if i < len(times) and times[i] == ts:
        values[i] = value
    else:
        times.insert(i, ts)
        values.insert(i, value)

def value_at(series, ts):
    times, values = series
    i = bisect_left(times, ts)
    if i == 0:
        raise KeyError(ts)
    return values[i - 1]

def changes_between(series, start, end):
    times, values = series
    lo = bisect_left(times, start)
    hi = bisect_right(times, end)
    return list(zip(times[lo:hi], values[lo:hi]))

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(log n) per query.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["record", "value_at", "changes_between"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import record, value_at
s = ([], [])
record(s, 10, "a")
record(s, 20, "b")
assert value_at(s, 15) == "a"
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import record, value_at, changes_between
    def missing(s, ts):
        try:
            value_at(s, ts)
        except KeyError:
            return True
        return False
    # original behavior
    s = ([], [])
    assert missing(s, 0)
    record(s, 20, "b")
    record(s, 10, "a")
    record(s, 30, "c")
    assert s == ([10, 20, 30], ["a", "b", "c"])
    assert missing(s, 9) and value_at(s, 11) == "a" and value_at(s, 25) == "b" and value_at(s, 99) == "c"
    record(s, 20, "B")
    assert s == ([10, 20, 30], ["a", "B", "c"])
    assert changes_between(s, 10, 30) == [(10, "a"), (20, "B"), (30, "c")]
    assert changes_between(s, 11, 19) == [] and changes_between(s, 30, 30) == [(30, "c")]
    assert changes_between(s, 31, 5) == []
    big = ([], [])
    t0 = time.perf_counter()
    for i in range(100000):
        record(big, 2 * i, i)
    assert all(value_at(big, 2 * i + 1) == i for i in range(100000))
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    assert value_at(s, 10) == "a" and value_at(s, 20) == "B" and value_at(s, 30) == "c"
    one = ([], [])
    record(one, -5, None)
    assert value_at(one, -5) is None and missing(one, -6)
    assert all(value_at(big, 2 * i) == i for i in range(100000))
""",
    },  # O(log n) per query
    {
        "id": "money_float_precision",
        "prompt": r"""تقسيم فاتورة: المحاسبة تجد فروقًا بقرش واحد.
السلوك الصحيح: amount نص بصيغة: إشارة - اختيارية، أرقام، ثم اختياريًا نقطة وخانة أو خانتان، مع مسافات محيطة محتملة. يجب أن يكون التحويل إلى قروش دقيقًا مهما كبر العدد. النصوص غير العددية (مثل "abc" أو "" أو "1.2.3") ترفع ValueError تحديدًا.

الشيفرة الحالية:

def to_cents(amount):
    return int(float(amount) * 100)

def split_cents(cents, people):
    if people <= 0:
        raise ValueError("people")
    base, extra = divmod(cents, people)
    return [base + 1 if i < extra else base for i in range(people)]

def split_bill(amount, people):
    return split_cents(to_cents(amount), people)

def format_cents(cents):
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}{whole}.{frac:02d}"

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(len + people).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["to_cents", "split_cents", "split_bill", "format_cents"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import split_bill, format_cents
assert split_bill("10.00", 3) == [334, 333, 333]
assert format_cents(5) == "0.05"
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import to_cents, split_cents, split_bill, format_cents
    def bad(fn):
        try:
            fn()
        except ValueError:
            return True
        return False
    # original behavior
    assert to_cents("10") == 1000 and to_cents("1.5") == 150 and to_cents(" 2.25 ") == 225
    assert to_cents("-3.50") == -350 and to_cents("0") == 0
    assert split_cents(-29, 3) == [-9, -10, -10]
    assert split_cents(2, 4) == [1, 1, 0, 0]
    assert format_cents(-5) == "-0.05" and format_cents(123456) == "1234.56"
    assert bad(lambda: split_bill("1", 0)) and bad(lambda: split_bill("1", -2))
    for text in ("abc", "", "  ", "1.2.3"):
        assert bad(lambda: to_cents(text)), repr(text)
    t0 = time.perf_counter()
    assert sum(to_cents("%d.25" % i) for i in range(100000)) == 100 * (99999 * 100000 // 2) + 25 * 100000
    assert sum(split_bill("1000.00", 100000)) == 100000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    assert to_cents("0.29") == 29 and to_cents("-0.29") == -29 and to_cents("4.35") == 435
    assert to_cents("90071992547409.93") == 9007199254740993
    assert to_cents("1" * 30 + ".99") == int("1" * 30 + "99")
    assert all(to_cents(format_cents(c)) == c for c in range(-10000, 10001))
""",
    },  # O(len + people)
    {
        "id": "float_range_drift",
        "prompt": r"""مولد فترات عشرية: تظهر أحيانًا خانة زائدة وقيم مثل 0.30000000000000004.
السلوك الصحيح: start و stop و step أعداد لها 6 منازل عشرية على الأكثر وقيمتها المطلقة <= 10^9. تعيد frange القيم start + i*step الأقل تمامًا من stop، محسوبة عشريًا بدقة (كل عنصر float يساوي أقرب تمثيل للقيمة العشرية الدقيقة). step <= 0 يرفع ValueError.

الشيفرة الحالية:

def frange(start, stop, step):
    if step <= 0:
        raise ValueError("step")
    values = []
    x = float(start)
    while x < stop:
        values.append(x)
        x += step
    return values

def bucket_labels(start, stop, step):
    return [f"{v:g}" for v in frange(start, stop, step)]

def count_slots(start, stop, step):
    return len(frange(start, stop, step))

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(n).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["frange", "bucket_labels", "count_slots"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import frange, count_slots
assert frange(0, 2, 0.5) == [0.0, 0.5, 1.0, 1.5]
assert count_slots(0, 3, 1) == 3
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import frange, bucket_labels, count_slots
    # original behavior
    assert frange(1, 1, 1) == [] and frange(5, 1, 1) == []
    assert frange(-1, 1, 0.5) == [-1.0, -0.5, 0.0, 0.5]
    assert frange(0, 1, 0.25) == [0.0, 0.25, 0.5, 0.75]
    assert all(type(v) is float for v in frange(0, 3, 1))
    assert bucket_labels(0, 1.5, 0.5) == ["0", "0.5", "1"]
    assert count_slots(2, 11, 3) == 3
    for step in (0, -1):
        try:
            frange(0, 1, step)
        except ValueError:
            continue
        raise AssertionError(step)
    t0 = time.perf_counter()
    big = frange(0, 100000, 0.5)
    assert len(big) == 200000 and big[-1] == 99999.5
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    assert frange(0, 1, 0.1) == [i / 10 for i in range(10)]
    assert count_slots(0, 1, 0.1) == 10
    assert frange(1, 1.3, 0.1) == [1.0, 1.1, 1.2]
    assert frange(-0.5, 0.5, 0.1) == [i / 10 for i in range(-5, 5)]
    assert frange(0, 1000, 0.1) == [i / 10 for i in range(10000)]
    assert frange(0, 0.000003, 0.000001) == [0.0, 0.000001, 0.000002]
""",
    },  # O(n)
    {
        "id": "undo_shallow_snapshot",
        "prompt": r"""لوحة خلايا مع تراجع: زر التراجع لا يغير شيئًا.
السلوك الصحيح: القيم في الخلايا غير قابلة للتعديل، والأبعاد >= 1. set_cell تحفظ نسخة قبل التعديل، وترفع IndexError للإحداثيات خارج اللوحة (ومنها السالبة) دون إضافة إلى التاريخ. undo تستعيد آخر نسخة وتعيد True، أو False إذا كان التاريخ فارغًا.

الشيفرة الحالية:

def new_board(rows, cols, fill=0):
    return {"grid": [[fill] * cols for _ in range(rows)], "history": []}

def checkpoint(board):
    board["history"].append(board["grid"].copy())

def set_cell(board, r, c, value):
    rows, cols = len(board["grid"]), len(board["grid"][0])
    if not (0 <= r < rows and 0 <= c < cols):
        raise IndexError((r, c))
    checkpoint(board)
    board["grid"][r][c] = value

def undo(board):
    if not board["history"]:
        return False
    board["grid"] = board["history"].pop()
    return True

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(rows * cols) per change.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["new_board", "checkpoint", "set_cell", "undo"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import new_board, set_cell
b = new_board(2, 2)
set_cell(b, 0, 0, 1)
assert b["grid"] == [[1, 0], [0, 0]]
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import new_board, checkpoint, set_cell, undo
    # original behavior
    b = new_board(2, 3, ".")
    assert b == {"grid": [[".", ".", "."], [".", ".", "."]], "history": []}
    assert b["grid"][0] is not b["grid"][1]
    assert undo(b) is False
    for r, c in ((-1, 0), (0, -1), (2, 0), (0, 3)):
        try:
            set_cell(b, r, c, "x")
        except IndexError:
            continue
        raise AssertionError((r, c))
    assert b["history"] == []
    set_cell(b, 1, 2, "x")
    assert b["grid"][1][2] == "x" and len(b["history"]) == 1
    assert undo(b) is True and b["history"] == []
    big = new_board(50, 50)
    t0 = time.perf_counter()
    for i in range(2000):
        set_cell(big, i % 50, (i // 50) % 50, i + 1)
    assert len(big["history"]) == 2000 and big["grid"][49][39] == 2000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    b = new_board(2, 2)
    set_cell(b, 0, 0, 1)
    set_cell(b, 0, 0, 2)
    set_cell(b, 1, 1, 3)
    assert undo(b) and b["grid"] == [[2, 0], [0, 0]]
    assert undo(b) and b["grid"] == [[1, 0], [0, 0]]
    assert undo(b) and b["grid"] == [[0, 0], [0, 0]]
    assert undo(b) is False
    checkpoint(b)
    b["grid"][0][1] = 9
    assert b["history"][-1] == [[0, 0], [0, 0]]
    while undo(big):
        continue
    assert big["grid"] == [[0] * 50 for _ in range(50)]
""",
    },  # O(rows * cols) per change
    {
        "id": "config_merge_shallow_copy",
        "prompt": r"""دمج الإعدادات: إعدادات مستأجر تتسرب إلى المستأجر التالي.
السلوك الصحيح: المدخلان أشجار من dict و list وقيم بسيطة (العمق <= 50). قاموس مع قاموس يُدمج تعاوديًا، وغير ذلك تحل قيمة override محل الأصل (القوائم تُستبدل ولا تُلحق). يجب ألا يتغير أي مدخل، وألا تتشارك النتيجة أي dict أو list مع المدخلين.

الشيفرة الحالية:

def _merge_into(target, source):
    for key, value in source.items():
        if isinstance(value, dict) and isinstance(target.get(key), dict):
            _merge_into(target[key], value)
        else:
            target[key] = value
    return target

def merge_config(defaults, override):
    return _merge_into(defaults.copy(), override)

def get_path(config, path):
    node = config
    for part in path.split("."):
        node = node[part]
    return node

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(size of both trees).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["merge_config", "get_path"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import merge_config, get_path
assert merge_config({"a": 1, "b": {"x": 1}}, {"b": {"y": 2}}) == {"a": 1, "b": {"x": 1, "y": 2}}
assert get_path({"a": {"b": 3}}, "a.b") == 3
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import merge_config, get_path
    # original behavior
    assert merge_config({}, {}) == {}
    assert merge_config({"a": {"b": 1}}, {"a": 5}) == {"a": 5}
    assert merge_config({"a": 5}, {"a": {"b": 1}}) == {"a": {"b": 1}}
    assert merge_config({"a": 1}, {"a": None}) == {"a": None}
    assert merge_config({"l": [1, 2]}, {"l": [3]}) == {"l": [3]}
    assert list(merge_config({"z": 1, "a": 2}, {"m": 3, "z": 4})) == ["z", "a", "m"]
    try:
        get_path({"a": {}}, "a.b")
    except KeyError:
        missing = True
    else:
        missing = False
    assert missing
    wide = {str(i): {"v": i} for i in range(20000)}
    t0 = time.perf_counter()
    out = merge_config(wide, {str(i): {"w": i} for i in range(20000)})
    assert out["19999"] == {"v": 19999, "w": 19999} and len(out) == 20000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    defaults = {"db": {"host": "h", "opts": {"ssl": True}}, "tags": ["a"]}
    pristine = {"db": {"host": "h", "opts": {"ssl": True}}, "tags": ["a"]}
    first = merge_config(defaults, {"db": {"host": "tenant1", "opts": {"ssl": False}}})
    assert defaults == pristine and first["db"]["host"] == "tenant1"
    assert merge_config(defaults, {}) == pristine
    second = merge_config(defaults, {})
    second["tags"].append("b")
    second["db"]["opts"]["ssl"] = 0
    assert defaults == pristine
    override = {"new": {"list": [1]}}
    third = merge_config(defaults, override)
    third["new"]["list"].append(2)
    assert override == {"new": {"list": [1]}}
""",
    },  # O(size of both trees)
    {
        "id": "dsu_recursion_limit",
        "prompt": r"""Union-Find: ينهار بـ RecursionError على سلاسل الدمج الطويلة.
السلوك الصحيح: union(a, b) تعلق جذر a تحت جذر b (فيبقى جذر b هو الجذر) وتعيد False إذا كانا في المجموعة نفسها. find تضغط المسار بالكامل وترفع KeyError للعنصر المجهول. تعيد groups قاموسًا من الجذر إلى الأعضاء بترتيب الإدراج. لا تغير اختيار الجذر (لا union by rank) ولا ترفع حد الاستدعاء.

الشيفرة الحالية:

def make_set(items):
    return {x: x for x in items}

def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

def union(parent, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra == rb:
        return False
    parent[ra] = rb
    return True

def groups(parent):
    result = {}
    for x in parent:
        result.setdefault(find(parent, x), []).append(x)
    return result

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(log n) amortized.
ممنوع: eval و exec و TODO و except: pass.
ممنوع استيراد: sys.""",
        "required_functions": ["make_set", "find", "union", "groups"],
        "forbidden_imports": ["sys"],
        "visible_tests": r"""from solution import make_set, find, union
p = make_set("abc")
union(p, "a", "b")
assert find(p, "a") == "b"
""",
        "hidden_tests": r"""def test_all():
    import random
    import time
    from solution import make_set, find, union, groups
    # original behavior
    p = make_set("abcd")
    assert union(p, "a", "b") is True and union(p, "b", "a") is False
    assert union(p, "c", "d") is True and union(p, "a", "c") is True
    assert all(find(p, x) == "d" for x in "abcd")
    assert groups(make_set([3, 1, 2])) == {3: [3], 1: [1], 2: [2]}
    try:
        find(p, "z")
    except KeyError:
        unknown = True
    else:
        unknown = False
    assert unknown
    p = make_set(range(5))
    for i in range(4):
        union(p, i, i + 1)
    assert find(p, 0) == 4 and all(p[i] == 4 for i in range(5))
    rng = random.Random(3)
    p, label = make_set(range(40)), list(range(40))
    for _ in range(100):
        a, b = rng.randrange(40), rng.randrange(40)
        ra, rb = label[a], label[b]
        assert union(p, a, b) == (ra != rb)
        label = [rb if v == ra else v for v in label]
        assert [find(p, i) for i in range(40)] == label
    assert groups(p) == {r: [i for i in range(40) if label[i] == r] for r in label}
    # bug fix
    n = 200000
    t0 = time.perf_counter()
    p = make_set(range(n))
    for i in range(n - 1):
        union(p, i, i + 1)
    assert find(p, 0) == n - 1
    assert groups(p) == {n - 1: list(range(n))}
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(log n) amortized
    {
        "id": "dependency_resolver_recursion",
        "prompt": r"""حل الاعتماديات: ينهار على السلاسل العميقة.
السلوك الصحيح: deps قاموس من الاسم إلى قائمة اعتمادياته. النتيجة ترتيب DFS اللاحق: تعالج الأهداف بترتيبها (أو مفاتيح deps)، والاعتماديات بترتيب كتابتها، وكل اسم مرة واحدة. الدورة ترفع ValueError برسالة "cycle at X" حيث X أول عقدة نشطة يعاد الوصول إليها، والاسم المفقود يرفع KeyError. يجب الحفاظ على الترتيب نفسه تمامًا.

الشيفرة الحالية:

def _visit(name, deps, state, order):
    if state.get(name) == "done":
        return
    if state.get(name) == "active":
        raise ValueError(f"cycle at {name}")
    state[name] = "active"
    for child in deps[name]:
        _visit(child, deps, state, order)
    state[name] = "done"
    order.append(name)

def resolve_order(deps, targets=None):
    state, order = {}, []
    for name in (deps if targets is None else targets):
        _visit(name, deps, state, order)
    return order

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(V + E).
ممنوع: eval و exec و TODO و except: pass.
ممنوع استيراد: sys و graphlib.""",
        "required_functions": ["resolve_order"],
        "forbidden_imports": ["sys", "graphlib"],
        "visible_tests": r"""from solution import resolve_order
assert resolve_order({"app": ["lib"], "lib": []}) == ["lib", "app"]
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import resolve_order as f
    def error(exc, *args):
        try:
            f(*args)
        except exc as e:
            return str(e)
        return None
    # original behavior
    assert f({}) == [] and f({"a": []}, []) == []
    assert f({"a": ["c", "b"], "b": [], "c": []}) == ["c", "b", "a"]
    diamond = {"top": ["l", "r"], "l": ["base"], "r": ["base"], "base": []}
    assert f(diamond) == ["base", "l", "r", "top"]
    assert f(diamond, ["r", "l", "r"]) == ["base", "r", "l"]
    assert f({"a": ["b", "b"], "b": []}) == ["b", "a"]
    assert diamond == {"top": ["l", "r"], "l": ["base"], "r": ["base"], "base": []}
    assert error(ValueError, {"a": ["b"], "b": ["a"]}) == "cycle at a"
    assert error(ValueError, {"x": ["y"], "y": ["y"]}) == "cycle at y"
    assert error(KeyError, {"a": ["ghost"]}) is not None
    assert error(KeyError, {}, ["a"]) is not None
    wide = {"base": [], **{i: ["base"] for i in range(50000)}}
    t0 = time.perf_counter()
    assert f(wide) == ["base"] + list(range(50000))
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    n = 100000
    chain = {i: [i + 1] for i in range(n)}
    chain[n] = []
    t0 = time.perf_counter()
    assert f(chain) == list(range(n, -1, -1))
    chain[n] = [n // 2]
    assert error(ValueError, chain) == "cycle at %d" % (n // 2)
    chain[n] = ["ghost"]
    assert error(KeyError, chain) is not None
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(V + E)
    {
        "id": "pricebook_stale_cache",
        "prompt": r"""دفتر أسعار بمنتجات مركبة: تغيير سعر مكوّن لا ينعكس على المنتجات المركبة.
السلوك الصحيح: المنتج إما له سعر مباشر أو وصفة [(part, qty), ...]، وآخر ضبط يلغي الآخر. لا توجد دورات والعمق <= 100. المكوّن المجهول يرفع KeyError. يجب إبقاء التخزين المؤقت، وإبطال المنتجات المتأثرة فقط (مسح الكاش كله مع كل تعديل مرفوض).

الشيفرة الحالية:

class PriceBook:
    def __init__(self):
        self._prices = {}
        self._recipes = {}
        self._cache = {}

    def set_price(self, item, cents):
        self._recipes.pop(item, None)
        self._prices[item] = cents
        self._cache.pop(item, None)

    def set_recipe(self, item, parts):
        self._prices.pop(item, None)
        self._recipes[item] = list(parts)
        self._cache.pop(item, None)

    def cost(self, item):
        if item not in self._cache:
            self._cache[item] = self._compute(item)
        return self._cache[item]

    def _compute(self, item):
        if item in self._prices:
            return self._prices[item]
        return sum(self.cost(part) * qty for part, qty in self._recipes[item])

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(1) cached query, O(affected) invalidation.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["PriceBook", "set_price", "set_recipe", "cost"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import PriceBook
b = PriceBook()
b.set_price("flour", 50)
b.set_recipe("bread", [("flour", 3)])
assert b.cost("bread") == 150
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import PriceBook
    def unknown(book, item):
        try:
            book.cost(item)
        except KeyError:
            return True
        return False
    # original behavior
    b = PriceBook()
    assert unknown(b, "x")
    parts = [("a", 2), ("b", 0)]
    b.set_recipe("c", parts)
    assert unknown(b, "c")
    b.set_price("a", 10)
    b.set_price("b", 7)
    parts.append(("a", 100))
    assert b.cost("c") == 20
    b.set_recipe("c", [("b", 3)])
    assert b.cost("c") == 21
    b.set_price("c", 5)
    assert b.cost("c") == 5
    b.set_recipe("c", [])
    assert b.cost("c") == 0
    deep = PriceBook()
    deep.set_price(0, 1)
    for i in range(1, 61):
        deep.set_recipe(i, [(i - 1, 1), (i - 1, 1)])
    big = PriceBook()
    for i in range(20000):
        big.set_price(i, 1)
    big.set_recipe("big", [(i, 1) for i in range(20000)])
    t0 = time.perf_counter()
    assert deep.cost(60) == 2 ** 60
    for i in range(20000):
        big.set_price("spare", i)
        assert big.cost("big") == 20000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    b = PriceBook()
    b.set_price("flour", 50)
    b.set_recipe("dough", [("flour", 2)])
    b.set_recipe("bread", [("dough", 1), ("flour", 1)])
    assert b.cost("bread") == 150
    b.set_price("flour", 60)
    assert b.cost("bread") == 180 and b.cost("dough") == 120
    b.set_recipe("dough", [("flour", 3)])
    assert b.cost("bread") == 240
    b.set_price("dough", 1)
    assert b.cost("bread") == 61
    b.set_recipe("flour", [("wheat", 2)])
    assert unknown(b, "bread")
    b.set_price("wheat", 4)
    assert b.cost("bread") == 9
    deep.set_price(0, 3)
    assert deep.cost(60) == 3 * 2 ** 60
""",
    },  # O(1) cached query, O(affected) invalidation
    {
        "id": "inventory_check_then_act_race",
        "prompt": r"""حجز المخزون متعدد الخيوط: يصبح المخزون سالبًا أحيانًا.
السلوك الصحيح: approve(sku, qty) استدعاء خارجي بطيء يجب أن يبقى خارج القفل. تعيد reserve القيمة False دون استدعاء approve إذا كان المتاح غير كافٍ، ولا تحجز أكثر من المتاح أبدًا. qty <= 0 يرفع ValueError، و sku المجهول يرفع KeyError، واستثناءات approve تمر كما هي دون تغيير المخزون.

الشيفرة الحالية:

import threading

class Inventory:
    def __init__(self, stock, approve):
        self._stock = dict(stock)
        self._approve = approve
        self._lock = threading.Lock()
        self._log = []

    def available(self, sku):
        with self._lock:
            return self._stock[sku]

    def history(self):
        with self._lock:
            return list(self._log)

    def reserve(self, sku, qty):
        if qty <= 0:
            raise ValueError("qty")
        if self.available(sku) < qty:
            return False
        if not self._approve(sku, qty):
            return False
        with self._lock:
            self._stock[sku] -= qty
            self._log.append((sku, qty))
        return True

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(1) per operation.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["Inventory", "available", "reserve", "history"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import Inventory
inv = Inventory({"x": 5}, lambda sku, qty: True)
assert inv.reserve("x", 3) is True
assert inv.available("x") == 2
""",
        "hidden_tests": r"""def test_all():
    import threading
    import time
    from solution import Inventory
    def raises(exc, fn):
        try:
            fn()
        except exc:
            return True
        return False
    # original behavior
    calls = []
    stock = {"x": 5}
    inv = Inventory(stock, lambda s, q: calls.append(q) or q != 2)
    assert inv.reserve("x", 6) is False and calls == []
    assert inv.reserve("x", 2) is False and inv.available("x") == 5
    assert inv.reserve("x", 5) is True and inv.available("x") == 0
    assert inv.history() == [("x", 5)] and stock == {"x": 5}
    assert raises(ValueError, lambda: inv.reserve("x", 0))
    assert raises(ValueError, lambda: inv.reserve("x", -1))
    assert raises(KeyError, lambda: inv.reserve("y", 1))
    def boom(s, q):
        raise RuntimeError("down")
    inv = Inventory({"x": 1}, boom)
    assert raises(RuntimeError, lambda: inv.reserve("x", 1))
    assert inv.available("x") == 1 and inv.history() == []
    inv = Inventory({"x": 1}, lambda s, q: inv.available(s) == 1)
    out = []
    worker = threading.Thread(target=lambda: out.append(inv.reserve("x", 1)), daemon=True)
    worker.start()
    worker.join(2)
    assert out == [True]
    inv = Inventory({"x": 100000}, lambda s, q: True)
    t0 = time.perf_counter()
    assert all([inv.reserve("x", 1) for _ in range(100000)])
    assert inv.available("x") == 0 and len(inv.history()) == 100000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    def race(stock, threads, qty):
        barrier = threading.Barrier(threads, timeout=5)
        def approve(s, q):
            barrier.wait()
            return True
        inv = Inventory({"x": stock}, approve)
        out = []
        workers = [threading.Thread(target=lambda: out.append(inv.reserve("x", qty)), daemon=True)
                   for _ in range(threads)]
        for w in workers:
            w.start()
        for w in workers:
            w.join(10)
        assert len(out) == threads
        return sum(out), inv.available("x"), len(inv.history())
    assert race(5, 2, 4) == (1, 1, 1)
    assert race(10, 20, 1) == (10, 0, 10)
""",
    },  # O(1) per operation
    {
        "id": "registry_duplicate_build_race",
        "prompt": r"""سجل كائنات كسول: تُنشأ اتصالات مكررة عند الطلبات المتزامنة.
السلوك الصحيح: تُستدعى factory(key) مرة واحدة فقط لكل مفتاح مهما تزامنت الطلبات، ويتلقى الجميع الكائن نفسه. بناء مفتاح لا يحجب مفتاحًا آخر (وقد تطلب factory مفتاحًا مختلفًا من السجل). القيمة None تُخزن، والاستثناء يمر ولا يُخزن فيعاد البناء لاحقًا.

الشيفرة الحالية:

import threading

class Registry:
    def __init__(self, factory):
        self._factory = factory
        self._values = {}
        self._lock = threading.Lock()

    def _lookup(self, key):
        with self._lock:
            return key in self._values, self._values.get(key)

    def _store(self, key, value):
        with self._lock:
            self._values[key] = value

    def get(self, key):
        found, value = self._lookup(key)
        if not found:
            value = self._factory(key)
            self._store(key, value)
        return value

    def invalidate(self, key):
        with self._lock:
            self._values.pop(key, None)

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(1) per cached get.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["Registry", "get", "invalidate"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import Registry
assert Registry(lambda k: k * 2).get(3) == 6
""",
        "hidden_tests": r"""def test_all():
    import threading
    import time
    from solution import Registry
    def spawn(fn):
        t = threading.Thread(target=fn, daemon=True)
        t.start()
        return t
    # original behavior
    calls = []
    r = Registry(lambda k: calls.append(k))
    assert r.get("a") is None and r.get("a") is None and calls == ["a"]
    r.invalidate("a")
    r.invalidate("missing")
    r.get("a")
    assert calls == ["a", "a"]
    attempts = []
    def flaky(k):
        attempts.append(k)
        if len(attempts) == 1:
            raise OSError("first")
        return "ok"
    r = Registry(flaky)
    try:
        r.get(1)
    except OSError:
        failed = True
    else:
        failed = False
    assert failed and r.get(1) == "ok" and r.get(1) == "ok" and len(attempts) == 2
    nested = Registry(lambda k: k if k == 0 else nested.get(k - 1) + 1)
    out = []
    spawn(lambda: out.append(nested.get(5))).join(2)
    assert out == [5]
    gate = threading.Event()
    r = Registry(lambda k: gate.wait(5) if k == "slow" else k)
    slow = spawn(lambda: r.get("slow"))
    fast = []
    spawn(lambda: fast.append(r.get("fast"))).join(2)
    assert fast == ["fast"]
    gate.set()
    slow.join(2)
    r = Registry(lambda k: k)
    t0 = time.perf_counter()
    assert all(r.get(i % 100) == i % 100 for i in range(200000))
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    entered, release = threading.Event(), threading.Event()
    built = []
    def build(k):
        built.append(k)
        entered.set()
        release.wait(5)
        return object()
    r = Registry(build)
    results = []
    workers = [spawn(lambda: results.append(r.get("db")))]
    assert entered.wait(2)
    workers += [spawn(lambda: results.append(r.get("db"))) for _ in range(7)]
    time.sleep(0.3)
    release.set()
    for w in workers:
        w.join(5)
    assert built == ["db"]
    assert len(results) == 8 and len({id(x) for x in results}) == 1
""",
    },  # O(1) per cached get
    {
        "id": "leaderboard_tie_break",
        "prompt": r"""لوحة المتصدرين: عند التعادل يتقدم المتأخر.
السلوك الصحيح: كل سجل (player, score, ts). يُعتمد لكل لاعب أعلى score، وعند تساويه أبكر ts. الترتيب: score تنازليًا، ثم ts تصاعديًا، ثم اسم اللاعب تصاعديًا. top إما None أو عدد >= 0. اللاعب المجهول في rank_of يرفع KeyError، والرتب تبدأ من 1.

الشيفرة الحالية:

def best_entries(records):
    best = {}
    for player, score, ts in records:
        current = best.get(player)
        if current is None or (score, -ts) > (current[0], -current[1]):
            best[player] = (score, ts)
    return best

def leaderboard(records, top=None):
    rows = [(score, ts, player) for player, (score, ts) in best_entries(records).items()]
    rows.sort(reverse=True)
    names = [player for _, _, player in rows]
    return names if top is None else names[:top]

def rank_of(records, player):
    names = leaderboard(records)
    if player not in names:
        raise KeyError(player)
    return names.index(player) + 1

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(n log n).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["best_entries", "leaderboard", "rank_of"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import leaderboard
assert leaderboard([("ann", 50, 1), ("bob", 70, 2)]) == ["bob", "ann"]
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import best_entries, leaderboard, rank_of
    # original behavior
    assert leaderboard([]) == [] and best_entries([]) == {}
    data = [("a", 5, 3), ("a", 9, 7), ("a", 9, 2), ("a", 1, 1), ("b", -4, 1)]
    copy = list(data)
    assert best_entries(data) == {"a": (9, 2), "b": (-4, 1)}
    assert leaderboard(data) == ["a", "b"] and data == copy
    assert leaderboard(iter(data), 1) == ["a"] and leaderboard(data, 0) == []
    assert leaderboard(data, 10) == ["a", "b"] and rank_of(data, "b") == 2
    try:
        rank_of(data, "zz")
    except KeyError:
        missing = True
    else:
        missing = False
    assert missing
    big = [(i, i, 0) for i in range(200000)]
    t0 = time.perf_counter()
    assert leaderboard(big, 3) == [199999, 199998, 199997]
    assert rank_of(big, 0) == 200000
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    assert leaderboard([("late", 10, 9), ("early", 10, 1)]) == ["early", "late"]
    assert leaderboard([("zed", 5, 1), ("amy", 5, 1)]) == ["amy", "zed"]
    mixed = [("d", 8, 4), ("c", 9, 9), ("b", 8, 2), ("a", 8, 4), ("d", 8, 1)]
    assert leaderboard(mixed) == ["c", "d", "b", "a"]
    assert leaderboard(mixed, 2) == ["c", "d"] and rank_of(mixed, "a") == 4
""",
    },  # O(n log n)
    {
        "id": "scheduler_fifo_tie_break",
        "prompt": r"""طابور مهام بالأولوية: المهام المتساوية تخرج أبجديًا لا بترتيب وصولها.
السلوك الصحيح: الأولوية الأعلى أولًا (أعداد صحيحة أو عشرية)، وعند التساوي الأقدم إضافة (FIFO) حتى مع تداخل push و pop. الأسماء قد تتكرر وقد لا تقبل المقارنة. pop من طابور فارغ يرفع IndexError.

الشيفرة الحالية:

import heapq

def new_queue():
    return []

def push(queue, name, priority):
    heapq.heappush(queue, (-priority, name))

def pop(queue):
    if not queue:
        raise IndexError("empty queue")
    return heapq.heappop(queue)[1]

def drain(queue):
    names = []
    while queue:
        names.append(pop(queue))
    return names

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(log n).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["new_queue", "push", "pop", "drain"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import new_queue, push, pop
q = new_queue()
push(q, "write", 1)
push(q, "alert", 5)
assert pop(q) == "alert"
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import new_queue, push, pop, drain
    def empty(q):
        try:
            pop(q)
        except IndexError:
            return True
        return False
    # original behavior
    q, other = new_queue(), new_queue()
    assert empty(q) and drain(q) == []
    for name, pr in (("low", -1), ("high", 2.5), ("mid", 2)):
        push(q, name, pr)
    assert empty(other)
    assert drain(q) == ["high", "mid", "low"] and empty(q)
    push(q, "x", 1)
    push(q, "x", 3)
    assert drain(q) == ["x", "x"]
    big = new_queue()
    t0 = time.perf_counter()
    for i in range(100000):
        push(big, i, i)
    assert drain(big) == list(range(99999, -1, -1))
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    push(q, "zeta", 1)
    push(q, "alpha", 1)
    assert drain(q) == ["zeta", "alpha"]
    push(q, "a", 1)
    push(q, "c", 1)
    assert pop(q) == "a"
    push(q, "b", 1)
    assert drain(q) == ["c", "b"]
    for name in (1, "1", None):
        push(q, name, 0)
    assert drain(q) == [1, "1", None]
    names = ["n%06d" % i for i in range(100000, 0, -1)]
    for name in names:
        push(big, name, 7)
    assert drain(big) == names
""",
    },  # O(log n)
    {
        "id": "username_unicode_normalization",
        "prompt": r"""تسجيل المستخدمين: يمكن انتحال اسم موجود بمحارف تبدو متطابقة.
السلوك الصحيح: المفتاح الموحد ينتج بالترتيب: تطبيع NFKC، ثم حذف U+200B و U+200C و U+200D و U+2060 و U+FEFF، ثم casefold، ثم اختزال كل تتابع مسافات بيضاء إلى مسافة واحدة مع قص الطرفين. الاسم الفارغ بعد التوحيد أو المحجوز يرفع ValueError. يُحفظ الاسم الأصلي كما كتبه المستخدم.

الشيفرة الحالية:

def normalize(name):
    return name.strip().lower()

def register(users, name):
    key = normalize(name)
    if not key:
        raise ValueError("empty name")
    if key in users:
        raise ValueError("name taken")
    users[key] = name
    return key

def is_taken(users, name):
    return normalize(name) in users

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(len).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["normalize", "register", "is_taken"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import register, is_taken
users = {}
assert register(users, "  Ada ") == "ada"
assert is_taken(users, "ADA")
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import normalize, register, is_taken
    def rejected(users, name):
        before = dict(users)
        try:
            register(users, name)
        except ValueError:
            return users == before
        return False
    # original behavior
    users = {}
    assert register(users, " Bob Smith ") == "bob smith"
    assert users == {"bob smith": " Bob Smith "}
    assert rejected(users, "BOB SMITH") and rejected(users, "") and rejected(users, " \t\n")
    assert is_taken(users, "bob smith") and not is_taken(users, "bobsmith")
    assert register(users, "مريم") == "مريم"
    big = {}
    t0 = time.perf_counter()
    for i in range(50000):
        register(big, "User%d" % i)
    assert len(big) == 50000 and is_taken(big, "USER49999")
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    users = {}
    for name in ("Straße", "Ada", "Jos\u00e9", "John Smith", "\u0644\u0627"):
        register(users, name)
    for twin in ("STRASSE", "\uff21\uff44\uff41", "ad\u200ba", "Jose\u0301",
                 "John\u00a0 \tSmith", "\ufeffjohn\u3000smith\u2060", "\ufefb"):
        assert is_taken(users, twin) and rejected(users, twin), repr(twin)
    assert rejected({}, "\u200b\ufeff") and rejected({}, "\u200d \u200c")
    assert normalize("A\u200b\u00a0B") == "a b"
""",
    },  # O(len)
    {
        "id": "config_unicode_line_breaks",
        "prompt": r"""ملف إعدادات: قيم منسوخة من محررات نصوص تنكسر أو تنشئ مفاتيح وهمية.
السلوك الصحيح: الأسطر يفصلها "\n" أو "\r\n" فقط، وكل محرف آخر (ومنه U+2028 و U+0085 و \x0c و "\r" في وسط السطر) جزء من القيمة. تُقص المسافة و tab فقط حول المفتاح والقيمة. # في أول السطر تعليق. غياب "=" أو المفتاح الفارغ يرفع ValueError، والمفتاح المكرر يأخذ الأخير.

الشيفرة الحالية:

def parse_line(line):
    body = line.strip(" \t")
    if not body or body.startswith("#"):
        return None
    key, sep, value = body.partition("=")
    if not sep or not key.strip(" \t"):
        raise ValueError(line)
    return key.strip(" \t"), value.strip(" \t")

def parse_config(text):
    config = {}
    for line in text.splitlines():
        item = parse_line(line)
        if item:
            config[item[0]] = item[1]
    return config

def dump_config(config):
    return "".join(f"{key}={value}\n" for key, value in config.items())

المطلوب: أصلح الخطأ المحدد بأصغر تعديل نظيف، دون كسر أي سلوك صحيح ودون إخفاء الاستثناءات. قدم الملف كاملًا.
التعقيد المطلوب: O(n).
ممنوع: eval و exec و TODO و except: pass.
ممنوع استيراد: re و configparser.""",
        "required_functions": ["parse_line", "parse_config", "dump_config"],
        "forbidden_imports": ["re", "configparser"],
        "visible_tests": r"""from solution import parse_config
assert parse_config("a=1\n# c\nb = 2") == {"a": "1", "b": "2"}
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import parse_line, parse_config, dump_config
    def bad(text):
        try:
            parse_config(text)
        except ValueError:
            return True
        return False
    # original behavior
    assert parse_config("") == {} and parse_config("\n\n  \t\n") == {}
    assert parse_config("a=1\r\nb=2\r\n") == {"a": "1", "b": "2"}
    assert parse_config("\t k \t= v = w \t") == {"k": "v = w"}
    assert parse_config("e=\n  # x=1\ne2=#") == {"e": "", "e2": "#"}
    assert parse_config("a=1\na=2") == {"a": "2"}
    assert parse_line("# c") is None and parse_line("x=1") == ("x", "1")
    assert bad("novalue") and bad("=1") and bad("a=1\n \t=2")
    assert dump_config({"a": "1", "b": ""}) == "a=1\nb=\n"
    big = {"k%d" % i: str(i) for i in range(100000)}
    t0 = time.perf_counter()
    assert parse_config(dump_config(big)) == big
    assert time.perf_counter() - t0 < 10.0
    # bug fix
    for ch in ("\u2028", "\u2029", "\x85", "\x0c", "\x0b", "\x1c", "\r"):
        value = "left" + ch + "right"
        assert parse_config("k=" + value + "\nz=1") == {"k": value, "z": "1"}, repr(ch)
        assert parse_config(dump_config({"k": value})) == {"k": value}
    assert parse_config("safe=a\u2028admin=true") == {"safe": "a\u2028admin=true"}
""",
    },  # O(n)
]

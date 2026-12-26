CLAUDE_HARD_TASKS = [
    {
        "id": "dijkstra_half_coupons",
        "prompt": r"""أقصر مسار مع قسائم خصم.
اكتب الدالة min_cost_with_coupons(n: int, edges: list[tuple[int, int, int]], src: int, dst: int, k: int) -> int
- الرسم موجّه، رؤوسه من 0 إلى n-1، وكل ضلع (u, v, w) وزنه w >= 0 (قد يكون عددًا ضخمًا).
- لديك k قسيمة على الأكثر (0 <= k <= 10). القسيمة تجعل تكلفة عبور واحد w // 2، ولا يجوز استخدام أكثر من قسيمة في العبور الواحد.
- أعد أقل تكلفة من src إلى dst، أو -1 إذا تعذر الوصول. إذا src == dst فالناتج 0.
- توجد أضلاع متوازية وحلقات ذاتية.
التعقيد المطلوب: O((n + m) * (k + 1) * log(n * (k + 1))).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["min_cost_with_coupons"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import min_cost_with_coupons
assert min_cost_with_coupons(3, [(0, 1, 10), (1, 2, 10), (0, 2, 25)], 0, 2, 0) == 20
assert min_cost_with_coupons(3, [(0, 1, 10), (1, 2, 10), (0, 2, 25)], 0, 2, 1) == 12
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import min_cost_with_coupons as f
    assert f(1, [], 0, 0, 5) == 0
    assert f(3, [(1, 0, 4), (1, 2, 4)], 0, 2, 3) == -1
    assert f(3, [(0, 1, 5), (1, 2, 5)], 0, 2, 2) == 4
    assert f(2, [(0, 1, 100), (0, 1, 7), (0, 1, 9)], 0, 1, 1) == 3
    assert f(2, [(0, 0, 0), (0, 1, 9)], 0, 1, 10) == 4
    g = [(0, 1, 100), (0, 2, 30), (2, 3, 30), (3, 1, 30)]
    assert [f(4, g, 0, 1, k) for k in range(4)] == [90, 50, 50, 45]
    assert f(3, [(0, 1, 2), (1, 2, 1000)], 0, 2, 1) == 502
    big = 10 ** 30
    assert f(3, [(0, 1, big), (1, 2, big + 1)], 0, 2, 1) == 15 * 10 ** 29
    assert f(3, [(0, 1, 0), (1, 0, 0), (1, 2, 1)], 0, 2, 0) == 1
    n = 50000
    edges = [(i, i + 1, 2) for i in range(n - 2, -1, -1)]
    edges += [(0, i, 10 ** 9) for i in range(2, n)]
    t0 = time.perf_counter()
    assert f(n, edges, 0, n - 1, 3) == 2 * (n - 1) - 3
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O((n + m) * k * log(n * k))
    {
        "id": "lex_topo_order",
        "prompt": r"""أصغر ترتيب طوبولوجي معجميًا.
اكتب الدالة lex_topo_order(n: int, edges: list[tuple[int, int]]) -> list[int] | None
- الضلع (u, v) يعني أن u يجب أن يظهر قبل v. الرؤوس من 0 إلى n-1.
- أعد أصغر ترتيب طوبولوجي معجميًا، أو None إذا وُجدت دورة (والحلقة الذاتية دورة).
- الأضلاع المكررة مسموحة. إذا n == 0 أعد []. لا تعدّل المدخلات.
التعقيد المطلوب: O((n + m) log n). ممنوع الاستدعاء الذاتي العميق.
ممنوع استيراد graphlib، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["lex_topo_order"],
        "forbidden_imports": ["graphlib"],
        "visible_tests": r"""from solution import lex_topo_order
assert lex_topo_order(3, [(2, 0)]) == [1, 2, 0]
assert lex_topo_order(2, [(0, 1), (1, 0)]) is None
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import lex_topo_order as f
    assert f(0, []) == []
    assert f(4, []) == [0, 1, 2, 3]
    assert f(1, [(0, 0)]) is None
    assert f(3, [(1, 0), (1, 0), (1, 0)]) == [1, 0, 2]
    assert f(4, [(0, 3), (3, 1)]) == [0, 2, 3, 1]
    assert f(3, [(2, 1)]) == [0, 2, 1]
    assert f(5, [(0, 1), (1, 2), (2, 3), (3, 1)]) is None
    edges = [(3, 1), (3, 2), (1, 0), (2, 0)]
    copy = list(edges)
    assert f(4, edges) == [3, 1, 2, 0]
    assert edges == copy
    n = 200000
    chain = [(i + 1, i) for i in range(n - 1)]
    star = [(n - 1, i) for i in range(n - 1)]
    t0 = time.perf_counter()
    assert f(n, chain) == list(range(n - 1, -1, -1))
    assert f(n, star) == [n - 1] + list(range(n - 1))
    assert f(n, chain + [(0, n - 1)]) is None
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O((n + m) log n)
    {
        "id": "multigraph_bridges",
        "prompt": r"""الجسور في رسم متعدد الأضلاع.
اكتب الدالة find_bridges(n: int, edges: list[tuple[int, int]]) -> list[int]
- الرسم غير موجّه وقد يكون غير متصل، ورؤوسه من 0 إلى n-1.
- أعد فهارس (مواقع في edges) كل الأضلاع الجسور مرتبة تصاعديًا.
- الضلعان المتوازيان (ولو بعكس الاتجاه) ليسا جسرين، والحلقة الذاتية ليست جسرًا أبدًا.
- يجب أن يعمل على سلسلة طولها 200000 دون RecursionError (أي بشكل تكراري).
التعقيد المطلوب: O(n + m) زمنًا ومساحة.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["find_bridges"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import find_bridges
assert find_bridges(3, [(0, 1), (1, 2)]) == [0, 1]
assert find_bridges(3, [(0, 1), (1, 2), (2, 0)]) == []
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import find_bridges as f
    assert f(1, []) == []
    assert f(2, [(0, 0), (0, 1), (1, 1)]) == [1]
    assert f(2, [(0, 1), (1, 0)]) == []
    assert f(3, [(0, 1), (0, 1), (1, 2)]) == [2]
    tri = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)]
    assert f(6, tri) == [3]
    assert f(6, [(4, 5), (0, 1), (1, 2), (2, 0)]) == [0]
    assert f(4, [(3, 2), (2, 1), (1, 0)]) == [0, 1, 2]
    assert f(5, [(0, 1), (1, 2), (2, 3), (3, 1), (3, 4)]) == [0, 4]
    assert f(5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]) == []
    n = 200000
    chain = [(i, i + 1) for i in range(n - 1)]
    t0 = time.perf_counter()
    assert f(n, chain) == list(range(n - 1))
    assert f(n, chain + [(n - 1, 0)]) == []
    assert f(n, chain + [(n // 2, 0)]) == list(range(n // 2, n - 1))
    assert time.perf_counter() - t0 < 15.0
""",
    },  # O(n + m)
    {
        "id": "offline_dynamic_connectivity",
        "prompt": r"""الاتصالية الديناميكية دون اتصال (Offline).
اكتب الدالة dynamic_components(n: int, ops: list[tuple]) -> list
العمليات:
- ("add", u, v): إضافة ضلع غير موجّه. الإضافة المتكررة تزيد تعدّده.
- ("remove", u, v): إزالة نسخة واحدة من الضلع ((u, v) و (v, u) متطابقان). إزالة ضلع غير موجود ترفع ValueError.
- ("connected", u, v): أضف إلى النتيجة True أو False.
- ("count",): أضف إلى النتيجة عدد المكونات المتصلة.
أعد قائمة إجابات الاستعلامات بالترتيب. الحلقات الذاتية مسموحة ولا تغير الاتصال. 1 <= n <= 100000.
التعقيد المطلوب: O((n + q log q) log n)، مثلًا شجرة قطع على الزمن مع DSU قابل للتراجع (دون ضغط مسار).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["dynamic_components"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import dynamic_components
assert dynamic_components(3, [("add", 0, 1), ("connected", 0, 1), ("count",)]) == [True, 2]
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import dynamic_components as f
    assert f(3, []) == []
    assert f(1, [("count",), ("connected", 0, 0)]) == [1, True]
    assert f(2, [("add", 0, 1), ("remove", 1, 0), ("connected", 0, 1), ("count",)]) == [False, 2]
    ops = [("add", 0, 1), ("add", 1, 0), ("remove", 0, 1), ("connected", 0, 1),
           ("remove", 0, 1), ("connected", 0, 1)]
    assert f(2, ops) == [True, False]
    ops = [("add", 0, 1), ("add", 1, 2), ("add", 0, 2), ("remove", 0, 1), ("connected", 0, 1),
           ("remove", 1, 2), ("connected", 0, 1), ("count",)]
    assert f(3, ops) == [True, False, 2]
    assert f(2, [("add", 0, 0), ("count",), ("remove", 0, 0), ("count",)]) == [2, 2]
    def bad(n, ops):
        try:
            f(n, ops)
        except ValueError:
            return True
        return False
    assert bad(3, [("add", 0, 1), ("remove", 0, 2)])
    assert bad(2, [("add", 0, 1), ("remove", 0, 1), ("remove", 0, 1)])
    base = [("add", a, b) for a, b in [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)]]
    ops = base + [("count",), ("remove", 3, 2), ("count",), ("connected", 0, 5),
                  ("add", 0, 5), ("count",), ("connected", 2, 3)]
    assert f(6, ops) == [1, 2, False, 1, True]
    n = 100000
    mid = n // 2
    ops = [("add", i, i + 1) for i in range(n - 1)]
    for _ in range(20000):
        ops += [("remove", mid, mid + 1), ("count",), ("add", mid, mid + 1), ("count",)]
    t0 = time.perf_counter()
    assert f(n, ops) == [2, 1] * 20000
    assert time.perf_counter() - t0 < 20.0
""",
    },  # O((n + q log q) log n)
    {
        "id": "grid_keys_doors",
        "prompt": r"""متاهة المفاتيح والأبواب.
اكتب الدالة shortest_path_with_keys(grid: list[str]) -> int
- '@' نقطة البداية (واحدة بالضبط)، '$' الهدف (واحد بالضبط)، '#' جدار، '.' فراغ.
- 'a'..'f' مفاتيح تُلتقط بمجرد الوقوف عليها وتبقى معك ويعاد استخدامها. 'A'..'F' أبواب لا تُعبر إلا بحمل المفتاح المقابل.
- الحركة في 4 اتجاهات. أعد أقل عدد خطوات إلى '$' أو -1 إذا استحال.
- جميع الصفوف بالطول نفسه، وقد تعود إلى خلية زرتها إذا تغيرت مفاتيحك.
التعقيد المطلوب: O(R * C * 2^K) حيث K عدد أنواع المفاتيح.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["shortest_path_with_keys"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import shortest_path_with_keys
assert shortest_path_with_keys(["@.$"]) == 2
assert shortest_path_with_keys(["@A$", "a##"]) == 4
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import shortest_path_with_keys as f
    assert f(["@#$"]) == -1
    assert f(["@A$"]) == -1
    assert f(["@$a"]) == 1
    assert f(["@A$", "..."]) == 4
    assert f(["@Aa$"]) == -1
    assert f(["b@A$"]) == -1
    assert f(["a@A.b", "####B", "####$"]) == 7
    assert f(["$A@...a"]) == 10
    assert f(["a.@.b", "##A##", "##B##", "##$##"]) == 11
    assert f(["@..", ".#.", "..$"]) == 4
    row = "a" + "." * 100000 + "@" + "." * 100000 + "A$"
    open_grid = ["@" + "." * 299] + ["." * 300] * 298 + ["." * 299 + "$"]
    t0 = time.perf_counter()
    assert f([row]) == 300004
    assert f(open_grid) == 598
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O(R * C * 2^K)
    {
        "id": "banded_edit_distance",
        "prompt": r"""مسافة التحرير المحدودة.
اكتب الدالة bounded_edit_distance(a: str, b: str, k: int) -> int
- أعد مسافة Levenshtein (إدراج وحذف واستبدال، كلفة كل منها 1، دون تبديل متجاورين) إذا كانت <= k، وإلا -1.
- k >= 0 وقد يكون أكبر بكثير من طولي النصين. النصوص قد تحتوي أي محارف Unicode.
التعقيد المطلوب: O((n + m) * min(k + 1, n + 1, m + 1)) زمنًا و O(min(k, n, m)) مساحة إضافية. الجدول الكامل O(n*m) مرفوض.
ممنوع استيراد difflib، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["bounded_edit_distance"],
        "forbidden_imports": ["difflib"],
        "visible_tests": r"""from solution import bounded_edit_distance
assert bounded_edit_distance("kitten", "sitting", 3) == 3
assert bounded_edit_distance("kitten", "sitting", 2) == -1
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import bounded_edit_distance as f
    assert f("", "", 0) == 0
    assert f("", "abc", 3) == 3 and f("abc", "", 2) == -1
    assert f("abc", "abc", 0) == 0 and f("abc", "abd", 0) == -1
    assert f("ab", "ba", 2) == 2
    assert f("flaw", "lawn", 5) == 2
    assert f("intention", "execution", 5) == 5 and f("intention", "execution", 4) == -1
    assert f("مرحبا", "مرحبا!", 1) == 1
    assert f("abcdef", "azced", 10) == 3 and f("azced", "abcdef", 3) == 3
    assert f("a", "b", 10 ** 9) == 1
    a = "a" * 200000
    b = "b" + "a" * 100000 + "c" + "a" * 99997 + "b"
    t0 = time.perf_counter()
    assert f(a, b, 5) == 3
    assert f(a, b, 2) == -1
    assert f(a, "a" * 100, 5) == -1
    assert f("ab" * 100000, "ba" * 100000, 4) == 2
    assert time.perf_counter() - t0 < 15.0
""",
    },  # O(n * k)
    {
        "id": "leaf_tree_min_cost",
        "prompt": r"""أقل كلفة لشجرة أوراق (Interval DP قابل للتسريع).
اكتب الدالة min_cost_leaf_tree(arr: list[int]) -> int
- ابنِ شجرة ثنائية كاملة أوراقها (من اليسار إلى اليمين) عناصر arr بالترتيب نفسه.
- قيمة كل عقدة داخلية = (أكبر ورقة في الفرع الأيسر) × (أكبر ورقة في الفرع الأيمن).
- أعد أقل مجموع ممكن لقيم العقد الداخلية. للقائمة الفارغة أو ذات العنصر الواحد الناتج 0.
- العناصر أعداد صحيحة >= 0 وقد تكون ضخمة. لا تعدّل المدخلات.
التعقيد المطلوب: O(n). حلول O(n^3) أو O(n^2) ستفشل.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["min_cost_leaf_tree"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import min_cost_leaf_tree
assert min_cost_leaf_tree([6, 2, 4]) == 32
assert min_cost_leaf_tree([4, 11]) == 44
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import min_cost_leaf_tree as f
    assert f([]) == 0 and f([7]) == 0
    assert f([5, 5, 5]) == 50
    assert f([1, 2, 3, 4, 5]) == 40
    assert f([5, 4, 3, 2, 1]) == 40
    assert f([0, 0, 9]) == 0
    assert f([3, 1, 5, 2]) == 28
    assert f([2, 9, 1, 9]) == 108
    assert f([10 ** 18] * 3) == 2 * 10 ** 36
    data = [6, 2, 4]
    assert f(data) == 32 and data == [6, 2, 4]
    n = 200000
    inc = list(range(1, n + 1))
    t0 = time.perf_counter()
    assert f(inc) == (n - 1) * n * (n + 1) // 3
    assert f(inc[::-1]) == (n - 1) * n * (n + 1) // 3
    assert f([1] * n) == n - 1
    assert time.perf_counter() - t0 < 8.0
""",
    },  # O(n)
    {
        "id": "disjoint_mask_product",
        "prompt": r"""أكبر حاصل ضرب طولين دون حروف مشتركة (Bitmask DP).
اكتب الدالة max_disjoint_product(words: list[str]) -> int
- الكلمات مكونة فقط من الحروف 'a' إلى 'q' (17 حرفًا)، وقد تتكرر الحروف أو الكلمات، وقد تكون الكلمة فارغة.
- أعد أكبر قيمة len(words[i]) * len(words[j]) حيث i != j ولا تشترك الكلمتان في أي حرف. إذا لم يوجد زوج فالناتج 0.
- قد يصل عدد الكلمات إلى 150000.
التعقيد المطلوب: O(L + 17 * 2^17) حيث L مجموع الأطوال (SOS DP). مقارنة كل زوج مرفوضة حتى بعد دمج الأقنعة المكررة.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["max_disjoint_product"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import max_disjoint_product
assert max_disjoint_product(["abc", "de", "abde"]) == 6
assert max_disjoint_product(["a", "a"]) == 0
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import max_disjoint_product as f
    assert f([]) == 0 and f(["abc"]) == 0
    assert f(["", "abc"]) == 0
    assert f(["aaaa", "bbb"]) == 12
    assert f(["ab", "abababab", "cd", "c"]) == 16
    assert f(["abc", "cde"]) == 0
    assert f(["abcp", "bam", "foo", "bag", "kefn", "abcdef"]) == 16
    assert f(["abcdefgh" * 3, "ijklmnopq" * 2]) == 432
    assert f(["abcdefghijklmnopq", "a"]) == 0
    rest = "bcdefghijklmnopq"
    words = ["a" + "".join(c for i, c in enumerate(rest) if m >> i & 1) for m in range(1 << 16)]
    words = words + words[::-1]
    t0 = time.perf_counter()
    assert f(words) == 0
    assert f(words + ["b" * 1000]) == 16000
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O(L + 17 * 2^17)
    {
        "id": "weighted_job_scheduling",
        "prompt": r"""جدولة المهام الموزونة مع استرجاع الحل.
اكتب الدالة schedule_jobs(jobs: list[tuple[int, int, int]]) -> tuple[int, list[int]]
- كل مهمة (start, end, profit) تشغل الفترة نصف المفتوحة [start, end) مع start < end (الأزمنة قد تكون سالبة).
- الربح قد يكون سالبًا أو صفرًا أو ضخمًا.
- أعد (أقصى ربح، فهارس المهام المختارة مرتبة حسب start) بحيث لا تتداخل المهام، ويجب أن يساوي مجموع أرباحها القيمة المعادة. عند تعدد الحلول المثلى يُقبل أي منها.
- اختيار لا شيء مسموح: (0, []). لا تعدّل المدخلات.
التعقيد المطلوب: O(n log n) زمنًا و O(n) مساحة (لا تخزن قائمة كاملة لكل حالة).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["schedule_jobs"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import schedule_jobs
assert schedule_jobs([(1, 3, 50), (2, 4, 10), (3, 5, 40)]) == (90, [0, 2])
assert schedule_jobs([]) == (0, [])
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import schedule_jobs as f
    def check(jobs, expected):
        original = list(jobs)
        total, idx = f(jobs)
        assert jobs == original
        assert total == expected
        assert len(set(idx)) == len(idx)
        assert all(0 <= i < len(jobs) for i in idx)
        assert sum(jobs[i][2] for i in idx) == total
        for x, y in zip(idx, idx[1:]):
            assert jobs[x][1] <= jobs[y][0]
    check([(0, 5, 5), (5, 10, 5)], 10)
    check([(0, 10, 100), (0, 1, 10), (1, 2, 10), (2, 3, 10)], 100)
    check([(0, 10, 25), (0, 1, 10), (1, 2, 10), (2, 3, 10)], 30)
    check([(0, 2, 7)] * 3, 7)
    check([(0, 1, -5), (2, 3, -1)], 0)
    check([(5, 9, 4), (-10, 0, 3), (0, 5, 2), (4, 6, 20)], 23)
    check([(0, 2, 1), (1, 4, 100)], 100)
    check([(0, 2, 4), (1, 3, 5), (2, 4, 4)], 8)
    check([(0, 1, 10 ** 20), (1, 2, 10 ** 20)], 2 * 10 ** 20)
    n = 200000
    jobs = [(i, i + 2, 1) for i in range(n)]
    t0 = time.perf_counter()
    check(jobs, n // 2)
    check(jobs[::-1], n // 2)
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O(n log n)
    {
        "id": "bounded_knapsack_monoqueue",
        "prompt": r"""حقيبة الظهر المحدودة بأعداد ضخمة.
اكتب الدالة bounded_knapsack(items: list[tuple[int, int, int]], capacity: int) -> int
- كل عنصر (weight, value, count) حيث الثلاثة أعداد صحيحة >= 0، و count قد يصل إلى 10^12.
- أعد أكبر قيمة كلية بوزن لا يتجاوز capacity (>= 0).
- العناصر ذات الوزن 0 تؤخذ كل نسخها. لا تعدّل المدخلات.
التعقيد المطلوب: O(n * W) زمنًا (طابور أحادي الاتجاه) و O(W) مساحة. فك النسخ واحدة واحدة مرفوض.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["bounded_knapsack"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import bounded_knapsack
assert bounded_knapsack([(2, 3, 2), (3, 4, 1)], 7) == 10
assert bounded_knapsack([], 10) == 0
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import bounded_knapsack as f
    assert f([(0, 5, 3), (1, 100, 1)], 0) == 15
    assert f([(1, 10, 0)], 5) == 0
    assert f([(6, 100, 5)], 5) == 0
    assert f([(3, 5, 1), (2, 3, 2)], 4) == 6
    assert f([(1, 1, 3), (5, 7, 1)], 10) == 10
    assert f([(1, 1, 10 ** 12)], 1000) == 1000
    assert f([(5, 10, 2), (4, 7, 3)], 13) == 24
    assert f([(1, 10 ** 18, 5)], 3) == 3 * 10 ** 18
    assert f([(2, 0, 9), (3, 4, 2)], 7) == 8
    items = [(2, 3, 2), (3, 4, 1)]
    assert f(items, 7) == 10 and items == [(2, 3, 2), (3, 4, 1)]
    big = [(1, 1, 10 ** 12)] + [(w, 3 * w, 10 ** 12) for w in range(2, 101)]
    t0 = time.perf_counter()
    assert f(big, 20000) == 60000
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O(n * W)
    {
        "id": "lfu_cache_o1",
        "prompt": r"""ذاكرة LFU من الصفر.
اكتب الصنف LFUCache(capacity: int) بالدالتين:
- get(key) -> القيمة أو -1 إذا لم يوجد المفتاح، وكل إصابة ناجحة تزيد تكرار المفتاح.
- put(key, value) -> None: تحديث مفتاح موجود يغير قيمته ويزيد تكراره. المفتاح الجديد يبدأ بتكرار 1. عند الامتلاء يُطرد الأقل تكرارًا، وعند التساوي الأقدم استخدامًا.
- capacity == 0 تعني عدم تخزين أي شيء. المفاتيح أي قيم قابلة للتجزئة. المفتاح المطرود يفقد تاريخه.
التعقيد المطلوب: O(1) لكل عملية (قواميس وقوائم مزدوجة الربط).
ممنوع استيراد collections و heapq و functools، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["LFUCache", "get", "put"],
        "forbidden_imports": ["collections", "heapq", "functools"],
        "visible_tests": r"""from solution import LFUCache
c = LFUCache(2)
c.put(1, 1)
c.put(2, 2)
assert c.get(1) == 1
c.put(3, 3)
assert c.get(2) == -1
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import LFUCache
    c = LFUCache(0)
    c.put(1, 1)
    assert c.get(1) == -1
    c = LFUCache(1)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == -1 and c.get(2) == 2
    c = LFUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1 and c.get(3) == 3
    c.put(4, 4)
    assert c.get(1) == -1 and c.get(3) == 3 and c.get(4) == 4
    c = LFUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)
    c.put(3, 3)
    assert c.get(2) == -1 and c.get(1) == 10 and c.get(3) == 3
    c = LFUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(2) == 2
    c.put(3, 3)
    c.put(1, 1)
    assert c.get(3) == -1 and c.get(2) == 2 and c.get(1) == 1
    c = LFUCache(3)
    for k in (1, 2, 3):
        c.put(k, k)
    for k in (3, 2, 1):
        assert c.get(k) == k
    c.put(4, 4)
    assert c.get(3) == -1 and c.get(1) == 1 and c.get(2) == 2 and c.get(4) == 4
    c = LFUCache(1)
    assert c.get("x") == -1
    c.put("x", 0)
    assert c.get("x") == 0
    n = 50000
    c = LFUCache(n)
    t0 = time.perf_counter()
    for i in range(n):
        c.put(i, i)
    for i in range(n):
        assert c.get(i) == i
    for i in range(n, 3 * n):
        c.put(i, i)
    assert c.get(0) == -1
    assert c.get(1) == 1 and c.get(n - 1) == n - 1
    assert c.get(3 * n - 1) == 3 * n - 1
    assert c.get(3 * n - 2) == -1 and c.get(n) == -1
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(1) per operation
    {
        "id": "lazy_range_tree",
        "prompt": r"""شجرة قطع بتحديثين كسولين.
اكتب الصنف RangeTree(values: list[int]) (الطول >= 1) بالدوال التالية، وكل المجالات شاملة للطرفين:
- assign(l, r, v): اجعل كل عنصر في المجال يساوي v.
- add(l, r, v): أضف v إلى كل عنصر في المجال.
- query_sum(l, r) -> int
- query_max(l, r) -> int
المجال غير الصالح (l > r أو l < 0 أو r >= n) يرفع IndexError. لا تعدّل قائمة الإدخال. انتبه لترتيب تركيب assign ثم add.
التعقيد المطلوب: بناء O(n)، وكل عملية O(log n).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["RangeTree", "assign", "add", "query_sum", "query_max"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import RangeTree
t = RangeTree([1, 2, 3])
assert t.query_sum(0, 2) == 6
t.add(0, 1, 5)
assert t.query_max(0, 2) == 7
""",
        "hidden_tests": r"""def test_all():
    import random
    import time
    from solution import RangeTree
    t = RangeTree([5])
    t.add(0, 0, -7)
    assert t.query_sum(0, 0) == -2 and t.query_max(0, 0) == -2
    t = RangeTree([0, 0, 0, 0])
    t.assign(0, 3, 5)
    t.add(1, 2, 3)
    assert t.query_sum(0, 3) == 26 and t.query_max(0, 3) == 8
    t.assign(2, 3, -1)
    assert t.query_sum(0, 3) == 11 and t.query_max(2, 3) == -1
    t.add(0, 3, 100)
    t.assign(0, 3, 0)
    assert t.query_sum(0, 3) == 0 and t.query_max(0, 3) == 0
    data = [-5, -2, -9]
    t = RangeTree(data)
    assert t.query_max(0, 2) == -2
    t.add(0, 2, -10 ** 20)
    assert t.query_max(0, 2) == -2 - 10 ** 20
    assert data == [-5, -2, -9]
    for op in (lambda: t.query_sum(2, 1), lambda: t.assign(-1, 0, 1), lambda: t.add(0, 3, 1)):
        try:
            op()
        except IndexError:
            continue
        raise AssertionError("expected IndexError")
    rng = random.Random(12345)
    ref = [rng.randint(-50, 50) for _ in range(37)]
    t = RangeTree(ref)
    for _ in range(1500):
        l, r = sorted((rng.randrange(37), rng.randrange(37)))
        kind, v = rng.randrange(4), rng.randint(-30, 30)
        if kind == 0:
            t.assign(l, r, v)
            ref[l:r + 1] = [v] * (r - l + 1)
        elif kind == 1:
            t.add(l, r, v)
            ref[l:r + 1] = [x + v for x in ref[l:r + 1]]
        elif kind == 2:
            assert t.query_sum(l, r) == sum(ref[l:r + 1])
        else:
            assert t.query_max(l, r) == max(ref[l:r + 1])
    n = 200000
    t0 = time.perf_counter()
    t = RangeTree([0] * n)
    rounds = 10000
    for i in range(rounds):
        t.assign(i, n - 1 - i, i)
        assert t.query_sum(0, n - 1) == i * (n - i - 1)
        assert t.query_max(0, i) == i
    t.add(0, n - 1, 1)
    assert t.query_sum(0, n - 1) == (rounds - 1) * (n - rounds) + n
    assert time.perf_counter() - t0 < 15.0
""",
    },  # O(log n) per operation
    {
        "id": "autocomplete_trie_topk",
        "prompt": r"""إكمال تلقائي بأعلى K من Trie.
اكتب الصنف AutocompleteTrie بالدوال:
- insert(word: str, weight: int) -> None: إدراج أو استبدال وزن الكلمة (قد يكون الوزن سالبًا أو أقل من السابق).
- delete(word: str) -> bool: احذف الكلمة وأعد True، أو False إذا لم تكن كلمة مخزنة.
- top_k(prefix: str, k: int) -> list[str]: أفضل k كلمات تبدأ بالبادئة، مرتبة بالوزن تنازليًا ثم معجميًا تصاعديًا. إذا k <= 0 أعد [].
الكلمة الفارغة "" كلمة صالحة، والبادئة "" تشمل الكل.
التعقيد المطلوب: insert و delete بزمن O(L * sigma)، و top_k مستقل عن العدد الكلي للكلمات (احفظ أكبر وزن في كل شجرة فرعية). المسح الكامل مرفوض.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["AutocompleteTrie", "insert", "delete", "top_k"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import AutocompleteTrie
t = AutocompleteTrie()
t.insert("car", 5)
t.insert("cat", 7)
t.insert("dog", 1)
assert t.top_k("ca", 2) == ["cat", "car"]
assert t.top_k("x", 3) == []
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import AutocompleteTrie
    t = AutocompleteTrie()
    assert t.top_k("", 5) == [] and t.delete("a") is False
    for w in ("b", "a", "ab"):
        t.insert(w, 1)
    assert t.top_k("", 3) == ["a", "ab", "b"]
    t = AutocompleteTrie()
    t.insert("aa", 10)
    t.insert("ab", 5)
    t.insert("aa", 1)
    assert t.top_k("a", 2) == ["ab", "aa"]
    assert t.delete("a") is False
    assert t.delete("ab") is True and t.delete("ab") is False
    assert t.top_k("", 9) == ["aa"]
    t = AutocompleteTrie()
    t.insert("a", 3)
    t.insert("abc", 2)
    assert t.delete("a") is True and t.top_k("", 5) == ["abc"]
    t.insert("a", 1)
    assert t.delete("abc") is True and t.top_k("", 5) == ["a"]
    t.insert("", 100)
    assert t.top_k("", 2) == ["", "a"]
    assert t.delete("") is True and t.top_k("", 2) == ["a"]
    assert t.top_k("", 0) == [] and t.top_k("", -1) == []
    t = AutocompleteTrie()
    t.insert("cats", -1)
    t.insert("cat", -5)
    t.insert("مرحبا", -2)
    assert t.top_k("cat", 3) == ["cats", "cat"]
    assert t.top_k("", 3) == ["cats", "مرحبا", "cat"]
    t = AutocompleteTrie()
    t0 = time.perf_counter()
    n = 60000
    for i in range(n):
        t.insert("w%05d" % i, i)
    for i in range(5000):
        top = ["w%05d" % (n - 1 - i - j) for j in range(3)]
        assert t.top_k("", 3) == top
        assert t.delete(top[0]) is True
    assert t.top_k("w000", 2) == ["w00099", "w00098"]
    assert time.perf_counter() - t0 < 12.0
""",
    },  # insert O(L * sigma), top_k O((L + k * L * sigma) * log)
    {
        "id": "sliding_window_rate_limiter",
        "prompt": r"""محدد معدل بنافذة منزلقة دقيقة وموزونة.
اكتب الصنف RateLimiter(limit: int, window: int) حيث limit >= 0 و window >= 1، وبالدالتين:
- allow(key, timestamp: int, cost: int = 1) -> bool: اقبل الطلب إذا كان مجموع تكاليف الطلبات المقبولة لهذا المفتاح في الفترة (timestamp - window, timestamp] مضافًا إليه cost لا يتجاوز limit. الطلب المرفوض لا يُسجل.
- used(key, timestamp: int) -> int: مجموع التكاليف المقبولة داخل النافذة نفسها.
قواعد الأخطاء: cost <= 0 يرفع ValueError. الأزمنة لكل مفتاح غير متناقصة عبر allow و used معًا (بما فيها الطلبات المرفوضة)، والزمن الأقدم من آخر زمن لنفس المفتاح يرفع ValueError دون تغيير الحالة. المفاتيح مستقلة.
التعقيد المطلوب: O(1) مطفأ لكل استدعاء.
ممنوع استيراد time و datetime، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["RateLimiter", "allow", "used"],
        "forbidden_imports": ["time", "datetime"],
        "visible_tests": r"""from solution import RateLimiter
r = RateLimiter(2, 10)
assert r.allow("a", 0) and r.allow("a", 5)
assert r.allow("a", 9) is False
assert r.allow("a", 10) is True
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import RateLimiter
    r = RateLimiter(1, 10)
    assert r.allow("a", 0) is True and r.allow("b", 0) is True
    assert r.allow("a", 5) is False
    assert r.allow("a", 10) is True
    r = RateLimiter(10, 100)
    assert r.allow("k", 0, 7) is True
    assert r.allow("k", 1, 4) is False
    assert r.allow("k", 1, 3) is True
    assert r.used("k", 1) == 10
    assert r.used("k", 100) == 3
    assert r.used("k", 101) == 0
    assert r.allow("z", 0, 11) is False
    assert RateLimiter(0, 5).allow("a", 1) is False
    def bad(fn):
        try:
            fn()
        except ValueError:
            return True
        return False
    r = RateLimiter(5, 10)
    assert r.allow("a", 100) is True
    assert bad(lambda: r.allow("a", 100, 0)) and bad(lambda: r.allow("a", 100, -1))
    assert r.allow("b", 5) is True
    assert bad(lambda: r.allow("a", 99)) and bad(lambda: r.used("a", 99))
    assert r.used("a", 100) == 1
    r = RateLimiter(2, 10 ** 18)
    assert r.allow(1, 10 ** 18) and r.allow(1, 10 ** 18) and not r.allow(1, 2 * 10 ** 18 - 1)
    assert r.allow(1, 2 * 10 ** 18)
    n = 200000
    t0 = time.perf_counter()
    r = RateLimiter(10 ** 9, 10 ** 9)
    assert all([r.allow("k", i) for i in range(n)])
    assert r.used("k", n) == n
    assert r.used("k", 10 ** 9 + n - 1) == 0
    r = RateLimiter(n // 2, 10 ** 9)
    assert sum(r.allow("k", i) for i in range(n)) == n // 2
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(1) amortized per call
    {
        "id": "indexed_min_heap",
        "prompt": r"""كومة صغرى مفهرسة من الصفر.
اكتب الصنف IndexedMinHeap بالدوال:
- push(key, priority): يرفع KeyError إذا كان المفتاح موجودًا.
- update(key, priority): رفع أو خفض الأولوية، ويرفع KeyError إذا لم يوجد.
- remove(key): يرفع KeyError إذا لم يوجد.
- pop() -> (key, priority) و peek() -> (key, priority): يرفعان IndexError عند الفراغ.
- __len__ و __contains__.
عند تساوي الأولوية يخرج الأقدم إدراجًا أولًا. update لا يغير ترتيب الإدراج الأصلي، أما الحذف ثم push فيعطي ترتيبًا جديدًا. المفاتيح قابلة للتجزئة وقد لا تقبل المقارنة فيما بينها.
التعقيد المطلوب: push و update و remove و pop بزمن O(log n)، و peek بزمن O(1).
ممنوع استيراد heapq و queue و bisect و sched و asyncio، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["IndexedMinHeap", "push", "update", "remove", "pop", "peek", "__len__", "__contains__"],
        "forbidden_imports": ["heapq", "queue", "bisect", "sched", "asyncio"],
        "visible_tests": r"""from solution import IndexedMinHeap
h = IndexedMinHeap()
h.push("a", 5)
h.push("b", 3)
assert h.pop() == ("b", 3)
assert len(h) == 1
""",
        "hidden_tests": r"""def test_all():
    import random
    import time
    from solution import IndexedMinHeap
    def raises(exc, fn):
        try:
            fn()
        except exc:
            return True
        return False
    h = IndexedMinHeap()
    assert raises(IndexError, h.pop) and raises(IndexError, h.peek)
    assert raises(KeyError, lambda: h.update("x", 1)) and raises(KeyError, lambda: h.remove("x"))
    h.push("x", 2)
    assert raises(KeyError, lambda: h.push("x", 1))
    assert h.peek() == ("x", 2) and len(h) == 1 and "x" in h and "y" not in h
    h = IndexedMinHeap()
    keys = [1, "1", (1,), frozenset(), None]
    for k in keys:
        h.push(k, 0)
    assert [h.pop()[0] for _ in keys] == keys
    h.push("a", 9)
    h.push("b", 5)
    h.update("a", 5)
    assert h.pop() == ("a", 5) and h.pop() == ("b", 5)
    h.push("a", 1)
    h.push("b", 1)
    h.remove("a")
    h.push("a", 1)
    assert h.pop() == ("b", 1) and h.pop() == ("a", 1)
    rng = random.Random(7)
    h, model, seq = IndexedMinHeap(), {}, 0
    for _ in range(5000):
        kind, k = rng.randrange(5), rng.randrange(40)
        p = rng.choice([-3, -1.5, 0, 2, 2.5, 7])
        if kind == 0 and k not in model:
            h.push(k, p)
            model[k] = (p, seq)
            seq += 1
        elif kind == 1 and k in model:
            h.update(k, p)
            model[k] = (p, model[k][1])
        elif kind == 2 and k in model:
            h.remove(k)
            del model[k]
        elif kind == 3 and model:
            best = min(model, key=model.get)
            assert h.pop() == (best, model.pop(best)[0])
        elif model:
            best = min(model, key=model.get)
            assert h.peek() == (best, model[best][0])
        assert len(h) == len(model) and (k in h) == (k in model)
    n = 100000
    t0 = time.perf_counter()
    h = IndexedMinHeap()
    for i in range(n):
        h.push(i, i)
    for i in range(n):
        h.update(i, -i)
    for i in range(0, n, 2):
        h.remove(i)
    assert [h.pop()[0] for _ in range(n // 2)] == list(range(n - 1, 0, -2))
    assert len(h) == 0
    assert time.perf_counter() - t0 < 15.0
""",
    },  # O(log n) per operation
    {
        "id": "cron_next_run",
        "prompt": r"""محلل Cron وحساب التشغيل التالي.
اكتب الدالة next_run(expr: str, after: tuple[int, int, int, int, int]) -> tuple[int, int, int, int, int] | None
حيث after وقت صالح بصيغة (year, month, day, hour, minute) بالتقويم الميلادي.
- expr خمسة حقول تفصلها مسافة بيضاء أو أكثر: الدقيقة 0-59، الساعة 0-23، يوم الشهر 1-31، الشهر 1-12، يوم الأسبوع 0-7 (0 و 7 = الأحد).
- كل حقل قائمة بفواصل من عناصر: * أو */s أو a أو a-b أو a-b/s. الخطوة تبدأ من أول المجال.
- أخطاء ترفع ValueError: عدد حقول خاطئ، قيمة خارج المجال، a > b، خطوة 0، عنصر فارغ، صيغة a/s، أي محرف غير متوقع.
- قاعدة اليوم: إذا لم يبدأ أي من حقلي يوم الشهر ويوم الأسبوع بالمحرف * يكفي تطابق أحدهما، وإلا يجب تطابق الاثنين.
- أعد أول وقت أكبر تمامًا من after، أو None إذا استحال التطابق أبدًا (تكرر التقويم كل 400 سنة).
التعقيد المطلوب: القفز بالأشهر والأيام، لا محاكاة دقيقة بدقيقة.
ممنوع استيراد datetime و calendar و time و zoneinfo، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["next_run"],
        "forbidden_imports": ["datetime", "calendar", "time", "zoneinfo"],
        "visible_tests": r"""from solution import next_run
assert next_run("*/15 * * * *", (2026, 12, 26, 10, 7)) == (2026, 12, 26, 10, 15)
assert next_run("0 0 1 1 *", (2026, 12, 26, 0, 0)) == (2027, 1, 1, 0, 0)
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import next_run as f
    assert f("30 8 * * *", (2026, 3, 1, 8, 30)) == (2026, 3, 2, 8, 30)
    assert f("* * * * *", (2026, 12, 31, 23, 59)) == (2027, 1, 1, 0, 0)
    assert f("0 0 29 2 *", (2026, 1, 1, 0, 0)) == (2028, 2, 29, 0, 0)
    assert f("0 0 29 2 *", (2096, 3, 1, 0, 0)) == (2104, 2, 29, 0, 0)
    assert f("0 0 30 2 *", (2026, 1, 1, 0, 0)) is None
    assert f("0 0 31 4,6,9,11 *", (2026, 1, 1, 0, 0)) is None
    assert f("0 12 13 * 5", (2026, 12, 26, 0, 0)) == (2027, 1, 1, 12, 0)
    assert f("0 0 */2 * 1", (2026, 12, 26, 0, 0)) == (2027, 1, 11, 0, 0)
    assert f("0 0 * * 7", (2026, 12, 26, 0, 0)) == (2026, 12, 27, 0, 0)
    assert f("0 0 * * 0", (2026, 12, 26, 0, 0)) == (2026, 12, 27, 0, 0)
    assert f("10-50/20 9-17/4 * * *", (2026, 6, 1, 9, 50)) == (2026, 6, 1, 13, 10)
    assert f("  5,1,3   0 * * * ", (2026, 1, 1, 0, 3)) == (2026, 1, 1, 0, 5)
    assert f("0 0 29 2 */7", (2004, 2, 29, 0, 0)) == (2032, 2, 29, 0, 0)
    invalid = ["* * * *", "* * * * * *", "60 * * * *", "* 24 * * *", "* * 0 * *", "* * * 13 *",
               "* * * * 8", "5-1 * * * *", "*/0 * * * *", "1,,2 * * * *", "a * * * *",
               "1/2 * * * *", "-1 * * * *"]
    for expr in invalid:
        try:
            f(expr, (2026, 1, 1, 0, 0))
        except ValueError:
            continue
        raise AssertionError(expr)
    t0 = time.perf_counter()
    for _ in range(1000):
        assert f("0 0 29 2 *", (2097, 1, 1, 0, 0)) == (2104, 2, 29, 0, 0)
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(days scanned) with month skipping, bounded by one 400-year cycle
    {
        "id": "strict_csv_state_machine",
        "prompt": r"""محلل CSV صارم بآلة حالات.
اكتب الدالة parse_csv(text: str, delimiter: str = ",") -> list[list[str]]
- السجلات تفصلها "\n" أو "\r\n". الـ "\r" المنفردة خارج الاقتباس خطأ.
- الحقل المقتبس يبدأ بـ " ، وداخله "" تعني " واحدة، ويحافظ على الفواصل وأسطر CR/LF كما هي. بعد إغلاقه يجب أن يأتي delimiter أو نهاية سطر أو نهاية النص.
- ترفع ValueError عند: " داخل حقل غير مقتبس، اقتباس غير مغلق، محرف بعد الاقتباس المغلق، أو delimiter ليس محرفًا واحدًا أو كان " أو \r أو \n.
- النص الفارغ يعطي []. نهاية سطر أخيرة لا تنشئ سجلًا إضافيًا. السطر الفارغ يعطي [""]. الفاصل في آخر السطر يعطي حقلًا فارغًا.
التعقيد المطلوب: O(n). تقطيع النص المتبقي المتكرر (s = s[1:]) مرفوض.
ممنوع استيراد csv و re و io، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["parse_csv"],
        "forbidden_imports": ["csv", "re", "io"],
        "visible_tests": r"""from solution import parse_csv
assert parse_csv("a,b\n1,2") == [["a", "b"], ["1", "2"]]
assert parse_csv('"x,y",z') == [["x,y", "z"]]
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import parse_csv as f
    assert f("") == []
    assert f("\n") == [[""]]
    assert f("a,") == [["a", ""]]
    assert f("a,\r\n") == [["a", ""]]
    assert f('""') == [[""]]
    assert f("a\n\nb\n") == [["a"], [""], ["b"]]
    q = '"'
    assert f('"a\r\nb\rc",' + q * 3 + "q" + q * 3 + "\r\nz") == [["a\r\nb\rc", '"q"'], ["z"]]
    assert f(" a ; b,c ", ";") == [[" a ", " b,c "]]
    assert f("a\t\tb", "\t") == [["a", "", "b"]]
    bad = [('a"b', ","), ('"abc', ","), ('"a"b', ","), ('"a" ,b', ","), ("a\rb", ","),
           ('"' * 3, ","), ("a", '"'), ("a", ",,"), ("a", "\n"), ("a", "")]
    for text, d in bad:
        try:
            f(text, d)
        except ValueError:
            continue
        raise AssertionError(repr((text, d)))
    big = '"' + 'a""' * 300000 + '",b'
    wide = "x," * 300000 + "x"
    tall = "1,2\r\n" * 200000
    t0 = time.perf_counter()
    assert f(big) == [['a"' * 300000, "b"]]
    assert f(wide) == [["x"] * 300001]
    assert f(tall) == [["1", "2"]] * 200000
    assert time.perf_counter() - t0 < 8.0
""",
    },  # O(n)
    {
        "id": "iterative_strict_json",
        "prompt": r"""محلل JSON صارم دون استدعاء ذاتي.
اكتب الدالة parse_json(text: str) وفق RFC 8259:
- object إلى dict، و array إلى list، و string إلى str، و true/false/null إلى True/False/None.
- العدد دون كسر أو أس يصبح int، وإلا float. لا أصفار بادئة، ولا "+" أولى، ولا ".5" ولا "1." ، وأرقام ASCII فقط.
- الهروب: \" \\ \/ \b \f \n \r \t و \uXXXX مع دمج أزواج surrogate، والـ surrogate المنفرد خطأ.
- المسافة البيضاء فقط: space و \t و \n و \r.
- ترفع ValueError عند: أي خطأ صياغة، مفتاح مكرر، فاصلة زائدة، محرف تحكم (< U+0020) داخل نص، NaN أو Infinity، أو بيانات زائدة بعد القيمة.
- يجب أن يعمل بعمق تداخل 100000 دون RecursionError.
التعقيد المطلوب: O(n).
ممنوع استيراد json و ast و re، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["parse_json"],
        "forbidden_imports": ["json", "ast", "re"],
        "visible_tests": r"""from solution import parse_json
assert parse_json('{"a": [1, 2.5, true, null]}') == {"a": [1, 2.5, True, None]}
assert parse_json('  "x\\n"  ') == "x\n"
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import parse_json as f
    assert type(f("1")) is int and type(f("1.0")) is float and type(f("1E2")) is float
    assert f("1E2") == 100.0 and f("-0") == 0 and f("-2.5e-1") == -0.25
    assert f("true") is True and f("false") is False and f("null") is None
    assert f(" [ ] ") == [] and f("{ }") == {} and f(str(10 ** 30)) == 10 ** 30
    assert f(r'"\u0645\ud83d\ude00"') == "\u0645\U0001F600"
    assert f(r'"\"\\\/\b\f\n\r\t"') == '"\\/\b\f\n\r\t'
    assert f('{"a":{"b":[{}, [[]], "c"]}, "":0}') == {"a": {"b": [{}, [[]], "c"]}, "": 0}
    def bad(s):
        try:
            f(s)
        except ValueError:
            return True
        return False
    invalid = ["", "  ", "[1,]", '{"a":1,}', "01", "+1", ".5", "1.", "1e", "tru", "[1 2]",
               '{"a" 1}', "{a:1}", "'a'", "NaN", "Infinity", "-", "[", "[1]]", "{} {}",
               '"abc', '"\x01"', r'"\x41"', r'"\u12g4"', r'"\ud800"', r'"\udc00"',
               r'"\ud800\u0041"', '{"a":1,"a":2}', "\u00a0 1", "\f1", "\u0661", "1_000", "[1}"]
    for s in invalid:
        assert bad(s), repr(s)
    d = 100000
    t0 = time.perf_counter()
    v = f("[" * d + "]" * d)
    depth = 1
    while v:
        assert len(v) == 1
        v = v[0]
        depth += 1
    assert depth == d
    v = f('{"a":' * d + "7" + "}" * d)
    for _ in range(d):
        v = v["a"]
    assert v == 7
    assert bad("[" * d)
    assert f("[" + ",".join(["123"] * 200000) + "]") == [123] * 200000
    assert f('"' + "y" * 1000000 + '"') == "y" * 1000000
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O(n)
    {
        "id": "exact_rational_expression",
        "prompt": r"""مقيّم تعابير بأعداد نسبية دقيقة.
اكتب الدالة evaluate(expr: str) -> tuple[int, int] تعيد (البسط، المقام) بأبسط صورة والمقام موجب.
القواعد (المسافة ' ' فقط مسموحة بين الرموز):
  expr  := term (('+' | '-') term)*
  term  := unary (('*' | '/') unary)*
  unary := ('+' | '-') unary | power
  power := atom ('^' unary)?
  atom  := number | '(' expr ')'
  number := digits ('.' digits)?
- لذلك: ^ تجميعها من اليمين، و -2^2 = -4، و 2^-1 = 1/2.
- الأس يجب أن تكون قيمته عددًا صحيحًا وإلا ValueError (و |الأس| <= 10000). 0^0 = 1.
- القسمة على صفر (ومنها 0^-1) ترفع ZeroDivisionError. أخطاء الصياغة ترفع ValueError.
- يجب أن يتحمل 100000 قوس متداخل أو إشارة أحادية متتالية دون RecursionError. لا يُستخدم float إطلاقًا.
التعقيد المطلوب: O(n) عملية على الرموز (عدا كلفة الأعداد الضخمة).
ممنوع استيراد fractions و decimal و ast و re و math، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["evaluate"],
        "forbidden_imports": ["fractions", "decimal", "ast", "re", "math"],
        "visible_tests": r"""from solution import evaluate
assert evaluate("1/2 + 1/3") == (5, 6)
assert evaluate("-2^2") == (-4, 1)
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import evaluate as f
    cases = {"2^3^2": (512, 1), "(-2)^2": (4, 1), "-2^-2": (-1, 4), "2^-1^2": (1, 2),
             "2^-1*3": (3, 2), "0.1+0.2": (3, 10), "1.50*2": (3, 1), "8/4/2": (1, 1),
             "10-4-3": (3, 1), "--3": (3, 1), "-+-+-3": (-3, 1), "0/5": (0, 1),
             "1/(-3)": (-1, 3), "(2/3)^-2": (9, 4), "(-2/3)^-3": (-27, 8), "0^0": (1, 1),
             "4^(4/2)": (16, 1), "1/3*3": (1, 1), "2^100/2^98": (4, 1),
             "10^30+1": (10 ** 30 + 1, 1), " 2 * ( 3 + 4 ) ": (14, 1)}
    for expr, expected in cases.items():
        assert f(expr) == expected, expr
    def raises(exc, s):
        try:
            f(s)
        except exc:
            return True
        return False
    for s in ["1/(2-2)", "0^-1", "5/0.0"]:
        assert raises(ZeroDivisionError, s), s
    for s in ["", "  ", "1 2", "2(3)", "1+", "()", "(1", "1)", ".5", "5.", "1..2",
              "2**3", "*1", "8^(1/3)", "a", "1\t+1"]:
        assert raises(ValueError, s), repr(s)
    d = 100000
    t0 = time.perf_counter()
    assert f("(" * d + "1" + ")" * d) == (1, 1)
    assert f("-" * (d + 1) + "5") == (-5, 1)
    assert f("1/3+" * d + "0") == (d, 3)
    assert f("1^" * d + "1") == (1, 1)
    assert time.perf_counter() - t0 < 12.0
""",
    },  # O(n) token operations
    {
        "id": "star_glob_linear",
        "prompt": r"""مطابقة نمط بالنجمة بزمن خطي دون regex.
اكتب الدالة glob_match(pattern: str, text: str) -> bool
- '*' تطابق أي سلسلة (ومنها الفارغة). '\' تجعل المحرف التالي حرفيًا أيًا كان. '\' وحيدة في آخر النمط ترفع ValueError.
- كل ما عدا ذلك حرفي (بما فيه ? و . و [ ]). المطابقة يجب أن تشمل النص كله.
التعقيد المطلوب: O(len(pattern) + len(text)) (مثلًا KMP لكل مقطع بين النجوم). التراجع الساذج و DP بحجم O(n*m) سيفشلان.
ممنوع استيراد re و fnmatch و glob و pathlib، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["glob_match"],
        "forbidden_imports": ["re", "fnmatch", "glob", "pathlib"],
        "visible_tests": r"""from solution import glob_match
assert glob_match("a*c", "abbbc") is True
assert glob_match("a\\*c", "abc") is False
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import glob_match as f
    assert f("", "") is True and f("", "a") is False
    assert f("*", "") is True and f("**", "abc") is True
    assert f("ab*ba", "aba") is False and f("ab*ba", "abba") is True
    assert f("a*a", "a") is False and f("a*a", "aa") is True
    assert f(r"\*", "*") is True and f(r"\*", "x") is False
    assert f("\\\\", "\\") is True and f(r"a\bc", "abc") is True
    assert f("a?c", "abc") is False and f("a?c", "a?c") is True
    assert f("[a].", "a") is False and f("[a].", "[a].") is True
    assert f("*ab*cd*", "xxcdxxabxx") is False and f("*ab*cd*", "xxabxxcdxx") is True
    assert f("*aabaaab*", "aabaabaaab") is True
    assert f("*aa*aa*", "aaa") is False and f("*aa*aa*", "aaaa") is True
    try:
        f("abc\\", "abc")
    except ValueError:
        dangling = True
    else:
        dangling = False
    assert dangling
    n = 500000
    needle = "a" * 5000 + "b" + "a" * 5000
    t0 = time.perf_counter()
    assert f("*" + needle + "*", "a" * (2 * n)) is False
    assert f("*" + needle + "*", "a" * n + "b" + "a" * n) is True
    assert f("*a" * 50000 + "*", "a" * 50000) is True
    assert f("*a" * 50001 + "*", "a" * 50000) is False
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(n + m)
    {
        "id": "general_crt_counting",
        "prompt": r"""مبرهنة الباقي الصيني العامة وعدّ الحلول.
اكتب دالتين، وكل معادلة (a, m) تعني x ≡ a (mod m) حيث a أي عدد صحيح و m >= 1:
- solve_congruences(eqs: list[tuple[int, int]]) -> tuple[int, int] | None
  أعد (x, L) حيث L المضاعف المشترك الأصغر و 0 <= x < L، أو None عند التناقض. القائمة الفارغة تعطي (0, 1).
  أي m <= 0 في أي موضع يرفع ValueError حتى لو وُجد تناقض قبله.
- count_in_range(eqs, lo: int, hi: int) -> int: عدد الأعداد x في [lo, hi] المحققة لكل المعادلات (0 إذا lo > hi).
المقاييس ليست بالضرورة أولية فيما بينها، والأعداد قد تتجاوز 10^30. ممنوع float.
التعقيد المطلوب: O(k log M).
ممنوع استيراد math و fractions، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["solve_congruences", "count_in_range"],
        "forbidden_imports": ["math", "fractions"],
        "visible_tests": r"""from solution import solve_congruences
assert solve_congruences([(2, 3), (3, 5), (2, 7)]) == (23, 105)
assert solve_congruences([(1, 2), (0, 4)]) is None
""",
        "hidden_tests": r"""def test_all():
    import math
    import time
    from solution import solve_congruences as f, count_in_range as g
    assert f([]) == (0, 1)
    assert f([(5, 1)]) == (0, 1)
    assert f([(-1, 10)]) == (9, 10)
    assert f([(2, 4), (4, 6)]) == (10, 12)
    assert f([(1, 4), (2, 6)]) is None
    assert f([(3, 7), (10, 7)]) == (3, 7) and f([(3, 7), (4, 7)]) is None
    m1, m2 = 10 ** 18 + 7, 10 ** 18 + 9
    x0 = 123456789012345678901234567
    assert f([(x0 % m1, m1), (x0 % m2, m2)]) == (x0, m1 * m2)
    assert f([(x0 % m2, m2), (x0 % m1, m1)]) == (x0, m1 * m2)
    for eqs in ([(1, 0)], [(1, -3)], [(1, 2), (0, 4), (1, 0)]):
        try:
            f(eqs)
        except ValueError:
            continue
        raise AssertionError(eqs)
    assert g([(2, 3)], -10, 10) == 7
    assert g([(0, 1)], 5, 5) == 1 and g([(0, 1)], 6, 5) == 0
    assert g([(1, 2), (0, 4)], -100, 100) == 0
    assert g([(0, 7)], 0, 10 ** 18) == 10 ** 18 // 7 + 1
    assert g([], -3, 3) == 7
    lcm = 1
    for m in range(1, 40):
        lcm = lcm * m // math.gcd(lcm, m)
    secret = 987654321098765
    eqs = [(secret % m, m) for m in range(1, 40)] * 2000
    t0 = time.perf_counter()
    assert f(eqs) == (secret % lcm, lcm)
    assert g(eqs, secret % lcm, secret % lcm + 10 * lcm) == 11
    assert time.perf_counter() - t0 < 8.0
""",
    },  # O(k log M)
    {
        "id": "business_minutes_calendar",
        "prompt": r"""إضافة دقائق عمل عبر العطل.
اكتب الدالة add_business_minutes(start_day: int, start_minute: int, duration: int, holidays: list[int]) -> tuple[int, int]
- الأيام أعداد صحيحة >= 0 واليوم 0 يوم اثنين. عطلة الأسبوع هي day % 7 في {5, 6}.
- ساعات العمل [540, 1020) بالدقائق من منتصف الليل (09:00 إلى 17:00)، و 0 <= start_minute <= 1439.
- أعد (day, minute) للحظة اكتمال دقيقة العمل رقم duration. عند نهاية يوم تمامًا أعد (day, 1020) لا صباح اليوم التالي.
- إذا duration == 0 أعد أول لحظة عمل >= البداية (الدقيقة 1020 ليست لحظة عمل).
- holidays غير مرتبة وقد تحوي تكرارات أو أيام عطلة أسبوعية (لا تُحسب مرتين). لا تعدّلها.
- duration < 0 يرفع ValueError، وقد تصل duration إلى 10^16.
التعقيد المطلوب: O(h log h + log(duration) * log h). المرور يومًا بيوم مرفوض.
ممنوع استيراد datetime و calendar، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["add_business_minutes"],
        "forbidden_imports": ["datetime", "calendar"],
        "visible_tests": r"""from solution import add_business_minutes
assert add_business_minutes(0, 540, 480, []) == (0, 1020)
assert add_business_minutes(4, 1000, 40, []) == (7, 560)
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import add_business_minutes as f
    assert f(0, 700, 0, []) == (0, 700)
    assert f(0, 0, 0, []) == (0, 540)
    assert f(0, 1020, 0, []) == (1, 540)
    assert f(5, 600, 0, []) == (7, 540)
    assert f(0, 600, 0, [0]) == (1, 540)
    assert f(1, 100, 1, []) == (1, 541)
    assert f(0, 1020, 1, []) == (1, 541)
    assert f(0, 540, 960, []) == (1, 1020)
    assert f(0, 540, 961, []) == (2, 541)
    hol = [7, 7, 5]
    assert f(4, 1019, 2, hol) == (8, 541) and hol == [7, 7, 5]
    assert f(0, 540, 481, [4, 2, 3, 1]) == (7, 541)
    assert f(14, 540, 480, [0, 1, 2]) == (14, 1020)
    assert f(0, 540, 480 * 5, []) == (4, 1020)
    assert f(0, 540, 480 * 5 + 1, []) == (7, 541)
    try:
        f(0, 540, -1, [])
    except ValueError:
        negative = True
    else:
        negative = False
    assert negative
    t0 = time.perf_counter()
    assert f(0, 540, 480 * 5 * 10 ** 12, []) == (7 * 10 ** 12 - 3, 1020)
    hol = [d for d in range(100000) if d % 7 < 5]
    for _ in range(3):
        assert f(0, 540, 1, hol) == (100002, 541)
    assert time.perf_counter() - t0 < 8.0
""",
    },  # O(h log h + log(duration) * log h)
    {
        "id": "fix_prefix_sum_counter",
        "prompt": r"""إصلاح خطأ خفي: عدّ المصفوفات الجزئية ذات المجموع k.
الدالة التالية يجب أن تعيد عدد المصفوفات الجزئية المتصلة غير الفارغة التي مجموعها k (الأعداد قد تكون سالبة أو ضخمة)، لكنها تخطئ:

def count_subarrays(nums, k, seen={0: 1}):
    total = 0
    prefix = 0
    for x in nums:
        prefix += x
        seen[prefix] = seen.get(prefix, 0) + 1
        total += seen.get(prefix - k, 0)
    return total

المطلوب: أصغر إصلاح نظيف لدالة count_subarrays(nums: list[int], k: int) -> int بحيث تكون صحيحة عند الاستدعاءات المتكررة وعند k == 0، دون تعديل المدخلات.
التعقيد المطلوب: O(n).
ممنوع استيراد itertools، وممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["count_subarrays"],
        "forbidden_imports": ["itertools"],
        "visible_tests": r"""from solution import count_subarrays
assert count_subarrays([1, 1, 1], 2) == 2
assert count_subarrays([1, 2, 3], 3) == 2
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import count_subarrays as f
    assert f([], 0) == 0
    assert f([0], 0) == 1
    assert f([0, 0, 0], 0) == 6
    assert f([1, -1, 0], 0) == 3
    assert f([1, 1, 1], 2) == 2 and f([1, 1, 1], 2) == 2
    assert f([-1, -1, 1], 0) == 1
    assert f([5], 5) == 1 and f([5], -5) == 0
    assert f([1, 2, 3], 0) == 0
    assert f([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
    big = 10 ** 20
    data = [big, -big, big]
    assert f(data, big) == 3 and data == [big, -big, big]
    n = 200000
    t0 = time.perf_counter()
    assert f([0] * n, 0) == n * (n + 1) // 2
    assert f([1] * n, 3) == n - 2
    assert time.perf_counter() - t0 < 8.0
""",
    },  # O(n)
    {
        "id": "fix_busiest_moment_sweep",
        "prompt": r"""إصلاح خطأ خفي: أكثر لحظة ازدحامًا.
المواصفة: لديك فترات نصف مفتوحة [start, end). أعد (أبكر لحظة يتحقق فيها أقصى عدد متزامن، ذلك العدد)، أو None إذا لم توجد أي فترة غير فارغة. الفترة التي فيها start == end فارغة وتُتجاهل، و start > end يرفع ValueError. لا تعدّل المدخلات.
الشيفرة الحالية الخاطئة:

def busiest_moment(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort(key=lambda e: e[0])
    best = cur = 0
    when = 0
    for t, delta in events:
        cur += delta
        if cur >= best:
            best = cur
            when = t
    return when, best

المطلوب: أصغر إصلاح نظيف لدالة busiest_moment(intervals: list[tuple[int, int]]).
التعقيد المطلوب: O(n log n).
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["busiest_moment"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import busiest_moment
assert busiest_moment([(1, 5), (2, 6), (8, 9)]) == (2, 2)
assert busiest_moment([]) is None
""",
        "hidden_tests": r"""def test_all():
    import time
    from solution import busiest_moment as f
    assert f([(1, 2), (2, 3)]) == (1, 1)
    assert f([(2, 3), (1, 2)]) == (1, 1)
    assert f([(0, 2), (1, 3), (10, 12), (11, 13)]) == (1, 2)
    assert f([(5, 5)]) is None
    assert f([(5, 5), (5, 5), (1, 2)]) == (1, 1)
    assert f([(-10, -5), (-7, -6)]) == (-7, 2)
    assert f([(0, 100), (10, 90), (20, 80)]) == (20, 3)
    assert f([(3, 4)] * 4) == (3, 4)
    data = [(9, 12), (1, 10)]
    assert f(data) == (9, 2) and data == [(9, 12), (1, 10)]
    assert f([(10 ** 18, 10 ** 18 + 1)]) == (10 ** 18, 1)
    try:
        f([(1, 2), (5, 1)])
    except ValueError:
        invalid = True
    else:
        invalid = False
    assert invalid
    n = 200000
    iv = [(i, i + 100000) for i in range(n)]
    t0 = time.perf_counter()
    assert f(iv) == (99999, 100000)
    assert f(iv[::-1]) == (99999, 100000)
    assert time.perf_counter() - t0 < 10.0
""",
    },  # O(n log n)
    {
        "id": "fix_sliding_window_max",
        "prompt": r"""إصلاح خطأ خفي: أقصى قيمة في نافذة منزلقة.
المواصفة: أعد قائمة أكبر قيمة في كل نافذة متصلة طولها k. إذا k <= 0 ارفع ValueError، وإذا k > len(nums) أعد []. لا تعدّل المدخلات.
الشيفرة الحالية الخاطئة:

from collections import deque

def window_max(nums, k):
    q = deque()
    out = []
    for i, x in enumerate(nums):
        while q and nums[q[0]] < x:
            q.popleft()
        q.append(i)
        if q[0] < i - k:
            q.popleft()
        if i >= k:
            out.append(nums[q[0]])
    return out

المطلوب: أصغر إصلاح نظيف لدالة window_max(nums: list, k: int) -> list.
التعقيد المطلوب: O(n). استدعاء max على كل نافذة مرفوض.
ممنوع: eval و exec و TODO و except: pass.""",
        "required_functions": ["window_max"],
        "forbidden_imports": [],
        "visible_tests": r"""from solution import window_max
assert window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
assert window_max([2, 1], 1) == [2, 1]
""",
        "hidden_tests": r"""def test_all():
    import random
    import time
    from solution import window_max as f
    assert f([], 1) == [] and f([1, 2], 3) == []
    assert f([4, 1, 3], 3) == [4]
    assert f([5, 4, 3, 2, 1], 2) == [5, 4, 3, 2]
    assert f([1, 2, 3, 4], 2) == [2, 3, 4]
    assert f([7, 7, 7, 1, 1], 2) == [7, 7, 7, 1]
    assert f([-4, -2, -5, -1], 2) == [-2, -2, -1]
    assert f([float("-inf"), 0.5, float("inf")], 2) == [0.5, float("inf")]
    for k in (0, -1):
        try:
            f([1], k)
        except ValueError:
            continue
        raise AssertionError(k)
    data = [2, 9, 4]
    assert f(data, 2) == [9, 9] and data == [2, 9, 4]
    rng = random.Random(99)
    for _ in range(500):
        arr = [rng.randint(-5, 5) for _ in range(rng.randrange(0, 15))]
        k = rng.randint(1, 16)
        assert f(arr, k) == [max(arr[i:i + k]) for i in range(len(arr) - k + 1)]
    n = 200000
    down = list(range(n, 0, -1))
    t0 = time.perf_counter()
    assert f(down, n // 2) == list(range(n, n // 2 - 1, -1))
    assert f(down[::-1], n // 2) == list(range(n // 2, n + 1))
    assert time.perf_counter() - t0 < 8.0
""",
    },  # O(n)
]

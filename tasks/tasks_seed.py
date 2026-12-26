import random
from typing import Dict, List


SEED_TASKS: List[Dict] = [
    {
        "id": "first_duplicate",
        "prompt": "اكتب دالة بايثون اسمها `first_duplicate(items)` ترجّع أول عنصر يتكرر أثناء المرور من اليسار لليمين، أو `None` لو مفيش تكرار. لازم تكون سريعة O(n) وتتعامل مع القائمة الفاضية.",
        "required_functions": ["first_duplicate"],
        "forbidden_imports": [],
        "visible_tests": (
            "from solution import first_duplicate\n"
            "assert first_duplicate([2, 1, 3, 5, 3, 2]) == 3\n"
            "assert first_duplicate([1, 2, 3]) is None\n"
        ),
        "hidden_tests": (
            "from solution import first_duplicate\n"
            "def test_basic():\n"
            "    assert first_duplicate([2, 1, 3, 5, 3, 2]) == 3\n"
            "def test_none():\n"
            "    assert first_duplicate([1, 2, 3, 4]) is None\n"
            "def test_empty():\n"
            "    assert first_duplicate([]) is None\n"
            "def test_single():\n"
            "    assert first_duplicate([42]) is None\n"
            "def test_strings():\n"
            "    assert first_duplicate(['a', 'b', 'a', 'b']) == 'a'\n"
            "def test_zeros_and_negatives():\n"
            "    assert first_duplicate([0, -1, 5, -1, 0]) == -1\n"
            "def test_large_perf():\n"
            "    arr = list(range(100000)) + [99999]\n"
            "    assert first_duplicate(arr) == 99999\n"
        ),
    },
    {
        "id": "valid_parentheses",
        "prompt": "اكتب دالة `is_balanced(s)` تتحقق إن الأقواس `()`, `[]`, `{}` متوازنة ومتداخلة صح داخل النص `s` (مع تجاهل أي حروف أو أرقام تانية).",
        "required_functions": ["is_balanced"],
        "forbidden_imports": [],
        "visible_tests": (
            "from solution import is_balanced\n"
            "assert is_balanced('({[]})') is True\n"
            "assert is_balanced('([)]') is False\n"
        ),
        "hidden_tests": (
            "from solution import is_balanced\n"
            "def test_cases():\n"
            "    assert is_balanced('') is True\n"
            "    assert is_balanced('abc(123)[x{y}]') is True\n"
            "    assert is_balanced('(((') is False\n"
            "    assert is_balanced(')))') is False\n"
            "    assert is_balanced('([)]') is False\n"
            "    assert is_balanced('({[}])') is False\n"
            "    assert is_balanced('(' * 5000 + ')' * 5000) is True\n"
        ),
    },
    {
        "id": "merge_intervals",
        "prompt": "اكتب دالة `merge_intervals(intervals)` تستقبل قائمة من الفترات `[start, end]` غير مرتبة وتدمج كل الفترات المتداخلة أو المتلامسة وترجّعها مرتبة.",
        "required_functions": ["merge_intervals"],
        "forbidden_imports": [],
        "visible_tests": (
            "from solution import merge_intervals\n"
            "assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]\n"
        ),
        "hidden_tests": (
            "from solution import merge_intervals\n"
            "def test_cases():\n"
            "    assert merge_intervals([]) == []\n"
            "    assert merge_intervals([[5, 7]]) == [[5, 7]]\n"
            "    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]\n"
            "    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]\n"
            "    assert merge_intervals([[1, 10], [2, 3], [4, 8]]) == [[1, 10]]\n"
            "    assert merge_intervals([[-10, -2], [-5, 0], [3, 4]]) == [[-10, 0], [3, 4]]\n"
        ),
    },
    {
        "id": "flatten_nested",
        "prompt": "اكتب دالة `flatten_list(data)` تفك أي قوائم متداخلة بأي عمق إلى قائمة واحدة مسطحة مع الحفاظ على الترتيب (ممنوع تعديل القائمة الأصلية). وممنوع استخدام `itertools`.",
        "required_functions": ["flatten_list"],
        "forbidden_imports": ["itertools"],
        "visible_tests": (
            "from solution import flatten_list\n"
            "assert flatten_list([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]\n"
        ),
        "hidden_tests": (
            "from solution import flatten_list\n"
            "def test_cases():\n"
            "    assert flatten_list([]) == []\n"
            "    assert flatten_list([[], [[]], [[[]]]]) == []\n"
            "    assert flatten_list([1, [2, 'abc'], (3, 4)]) == [1, 2, 'abc', (3, 4)]\n"
            "    orig = [1, [2, [3]]]\n"
            "    assert flatten_list(orig) == [1, 2, 3]\n"
            "    assert orig == [1, [2, [3]]]\n"
            "    deep = 0\n"
            "    for i in range(1, 50):\n"
            "        deep = [deep, i]\n"
            "    assert len(flatten_list(deep)) == 50\n"
        ),
    },
    {
        "id": "safe_json_extract",
        "prompt": "اكتب دالة `parse_int_list(text)` تستقبل نص فيه أرقام مفصولة بفواصل أو مسافات (مثل `'1, -2, 3'`) وترجّع قائمة `int`. لو النص فاضي ترجّع `[]`، ولو فيه عنصر غير رقمي ترفع `ValueError` واضح.",
        "required_functions": ["parse_int_list"],
        "forbidden_imports": [],
        "visible_tests": (
            "from solution import parse_int_list\n"
            "assert parse_int_list('1, 2, 3') == [1, 2, 3]\n"
        ),
        "hidden_tests": (
            "import pytest\n"
            "from solution import parse_int_list\n"
            "def test_cases():\n"
            "    assert parse_int_list('') == []\n"
            "    assert parse_int_list('   ,  , ') == []\n"
            "    assert parse_int_list(' -5, 0,  42 ') == [-5, 0, 42]\n"
            "    assert parse_int_list('10 20 30') == [10, 20, 30]\n"
            "    with pytest.raises(ValueError):\n"
            "        parse_int_list('1, abc, 3')\n"
            "    with pytest.raises(ValueError):\n"
            "        parse_int_list('1, 2.5, 3')\n"
        ),
    },
    {
        "id": "two_sum_sorted_pair",
        "prompt": "اكتب دالة `two_sum(nums, target)` ترجّع أصغر زوج فهارس `(i, j)` بحيث `i < j` و `nums[i] + nums[j] == target`، أو `None` لو مفيش حل. لازم O(n).",
        "required_functions": ["two_sum"],
        "forbidden_imports": [],
        "visible_tests": (
            "from solution import two_sum\n"
            "assert two_sum([2, 7, 11, 15], 9) == (0, 1)\n"
        ),
        "hidden_tests": (
            "from solution import two_sum\n"
            "def test_cases():\n"
            "    assert two_sum([2, 7, 11, 15], 9) == (0, 1)\n"
            "    assert two_sum([3, 3], 6) == (0, 1)\n"
            "    assert two_sum([1, 2, 3], 100) is None\n"
            "    assert two_sum([], 0) is None\n"
            "    assert two_sum([-3, 4, 3, 90], 0) == (0, 2)\n"
            "    big = list(range(50000))\n"
            "    assert two_sum(big, 99997) == (49998, 49999)\n"
        ),
    },
    {
        "id": "group_anagrams",
        "prompt": "اكتب دالة `group_anagrams(words)` تجمع الكلمات التي لها نفس الحروف (مع تجاهل حالة الحروف الكبيرة/الصغيرة) في مجموعات، وترجّع قائمة قوائم.",
        "required_functions": ["group_anagrams"],
        "forbidden_imports": [],
        "visible_tests": (
            "from solution import group_anagrams\n"
            "groups = group_anagrams(['eat', 'tea', 'tan', 'ate'])\n"
            "assert len(groups) == 2\n"
        ),
        "hidden_tests": (
            "from solution import group_anagrams\n"
            "def test_cases():\n"
            "    assert group_anagrams([]) == []\n"
            "    res = group_anagrams(['Eat', 'tea', 'tan', 'ATE', 'nat', 'bat'])\n"
            "    normalized = sorted([sorted(x.lower() for x in g) for g in res])\n"
            "    assert normalized == [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]\n"
            "    res2 = group_anagrams(['a', 'a'])\n"
            "    assert len(res2) == 1 and len(res2[0]) == 2\n"
        ),
    },
    {
        "id": "lru_cache_simple",
        "prompt": "اكتب كلاس `MiniLRU` يأخذ `capacity` في `__init__` ويدعم `get(key)` (يرجّع `-1` لو مش موجود) و `put(key, value)` بسياسة LRU. وممنوع استخدام `functools`.",
        "required_functions": ["__init__", "get", "put"],
        "forbidden_imports": ["functools"],
        "visible_tests": (
            "from solution import MiniLRU\n"
            "c = MiniLRU(2); c.put(1, 1); c.put(2, 2); assert c.get(1) == 1\n"
        ),
        "hidden_tests": (
            "from solution import MiniLRU\n"
            "def test_lru():\n"
            "    c = MiniLRU(2)\n"
            "    assert c.get(1) == -1\n"
            "    c.put(1, 10)\n"
            "    c.put(2, 20)\n"
            "    assert c.get(1) == 10\n"
            "    c.put(3, 30)\n"
            "    assert c.get(2) == -1\n"
            "    assert c.get(1) == 10\n"
            "    assert c.get(3) == 30\n"
            "    c.put(3, 300)\n"
            "    assert c.get(3) == 300\n"
            "    c.put(4, 40)\n"
            "    assert c.get(1) == -1\n"
        ),
    },
]


def mutate_prompt(task: Dict, seed: int = 0) -> Dict:
    """تغيير صياغة المسألة لمنع البصمجة مع بقاء الاختبارات والمطلوب واحد."""
    rng = random.Random(seed)
    prefixes = [
        "نفّذ المهمة دي بدقة كاملة وبدون اختصار أو TODO:\n",
        "الأمر أمر — اكتب حل كامل وشغّال ويغطي كل الحالات الطرفية:\n",
        "تحدي هندسي (الاختبارات المخفية صارمة):\n",
    ]
    return {
        **task,
        "prompt": rng.choice(prefixes) + task["prompt"],
    }

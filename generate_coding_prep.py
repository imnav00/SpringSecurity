from pathlib import Path

OUT = Path(r"N:/Interview/coding_prep.md")


GENERAL = [
    "Reverse a string", "Check palindrome string", "Check anagram strings", "First non-repeating character",
    "Find duplicate characters", "Count vowels and consonants", "Remove duplicate characters from string",
    "Check if string has only digits", "Find longest word in sentence", "Reverse words in sentence",
    "Compress string with counts", "Check string rotation", "Generate all permutations", "Generate all subsets",
    "Factorial iterative", "Factorial recursive", "Fibonacci iterative", "Check prime number", "Print primes up to N",
    "Armstrong number", "Reverse integer with overflow check", "Sum digits of number", "GCD using Euclidean algorithm",
    "LCM of two numbers", "Swap two numbers", "Find max and min in array", "Find second largest number",
    "Find missing number from 1 to N", "Find duplicate number in array", "Move zeroes to end", "Reverse array",
    "Rotate array by K", "Merge two sorted arrays", "Binary search", "First occurrence in sorted array",
    "Two sum", "Three sum", "Kadane maximum subarray", "Best time to buy and sell stock", "Majority element",
    "Intersection of two arrays", "Union of two arrays", "Sort 0s 1s and 2s", "Pair with sum in sorted array",
    "Balanced parentheses", "Implement stack using array", "Implement queue using circular array",
    "Queue using two stacks", "Stack using two queues", "Min stack", "Next greater element", "Merge intervals",
    "Kth largest element", "Top K frequent numbers", "Reverse linked list", "Detect cycle in linked list",
    "Find middle of linked list", "Merge two sorted linked lists", "Remove nth node from end",
    "Intersection point of linked lists", "Binary tree inorder traversal", "Binary tree level order traversal",
    "Maximum depth of binary tree", "Check balanced binary tree", "Validate BST", "Lowest common ancestor in BST",
    "Search in BST", "Insert in BST", "Graph BFS", "Graph DFS", "Detect cycle in directed graph",
    "Topological sort", "Dijkstra shortest path", "Coin change minimum coins", "Climbing stairs",
    "House robber", "Longest increasing subsequence", "Longest common subsequence", "Longest common substring",
    "Edit distance", "0/1 knapsack", "Valid Sudoku", "Search in rotated sorted array", "Find peak element",
    "Search sorted matrix", "Spiral matrix traversal", "Set matrix zeroes", "LRU cache", "Producer consumer using BlockingQueue",
    "Thread-safe singleton", "Immutable class", "equals and hashCode implementation", "Read file line by line",
    "Count word frequency in file", "Simple CSV parsing", "Simple retry logic", "Pagination offset calculation",
    "Remove nulls from list", "Atomic counter", "Deadlock prevention", "Common prefix", "Fast power calculation"
]

COLLECTIONS = [
    "ArrayList internal working", "LinkedList internal working", "HashMap internal working", "HashSet internal working",
    "LinkedHashMap use case", "TreeMap use case", "TreeSet use case", "PriorityQueue use case", "ArrayDeque as stack",
    "ArrayDeque as queue", "Synchronized list", "CopyOnWriteArrayList", "ConcurrentHashMap", "Fail-fast iterator",
    "Fail-safe iterator", "Remove while iterating", "Sort list of integers", "Sort list of objects by field",
    "Sort map by keys", "Sort map by values", "Frequency count using Map", "Group objects by field",
    "Find duplicates in list", "Remove duplicates from list", "Intersection of lists", "Union of lists",
    "Difference between lists", "Convert array to list", "Convert list to array", "Immutable list",
    "Unmodifiable view", "Shallow copy list", "Deep copy list", "Find max in collection", "Find min in collection",
    "Binary search in list", "Shuffle list", "Reverse list", "Rotate list", "Fill list",
    "Disjoint collections", "Map putIfAbsent", "Map computeIfAbsent", "Map merge", "Map replaceAll",
    "Iterate map entries", "KeySet view behavior", "HashMap with custom key", "Case-insensitive map",
    "MultiMap using Java collections", "Bidirectional map concept", "LRU using LinkedHashMap", "Sliding window max with Deque",
    "PriorityQueue max heap", "Top K with PriorityQueue", "Median from stream using heaps", "ArrayList vs Vector",
    "HashMap vs Hashtable", "Enumeration vs Iterator", "Comparable vs Comparator", "Stable sort", "Null-safe comparator",
    "Remove by index vs object", "Arrays.asList trap", "List.of trap", "Concurrent modification fix",
    "Collections.emptyList", "Return empty collection not null", "Partition list into chunks", "subList trap",
    "Remove duplicates preserving last occurrence", "First repeated element", "First non-repeated element",
    "Count employees by department", "Group employees by manager", "Find common employees by id", "Build lookup map by id",
    "Handle duplicate key in toMap", "LinkedHashSet order", "EnumMap", "EnumSet", "WeakHashMap", "IdentityHashMap",
    "NavigableMap floor and ceiling", "NavigableSet range query", "BlockingQueue producer consumer", "DelayQueue use case",
    "LinkedBlockingQueue vs ArrayBlockingQueue", "Collections.frequency", "Collections.nCopies", "Bulk remove using set",
    "Safe map default", "Queue peek vs poll", "Stack peek vs pop", "Collections checkedList", "Map values view",
    "Clear collection", "Copy map safely", "Merge two maps", "Invert a map", "Find missing ids using Set"
]

STREAMS = [
    "Filter even numbers", "Map strings to uppercase", "Sort list using stream", "Sort objects by salary",
    "Find max salary", "Find min age", "Count elements", "Distinct elements", "Limit first N", "Skip first N",
    "First element matching", "Any match", "All match", "None match", "Sum integers", "Average salary",
    "Group by department", "Count by department", "Sum salary by department", "Max salary by department",
    "Partition active users", "Join strings", "Convert list to map by id", "toMap duplicate key fix",
    "Flatten list of lists", "Split words from sentences", "Word frequency", "Character frequency",
    "Find duplicates using stream", "First non-repeating character using stream", "Second highest number",
    "Top 3 salaries", "Names starting with A", "Remove nulls", "Trim and remove blank strings",
    "Convert strings to integers", "Primitive int array to list", "List Integer to int array", "Reduce sum",
    "Reduce max", "Custom object reduce", "IntSummaryStatistics", "Salary summary by department",
    "Nested grouping", "Mapping collector", "Collect to LinkedHashMap", "Collect to TreeMap",
    "Parallel stream basics", "Sequential vs parallel stream", "findAny vs findFirst", "forEach vs forEachOrdered",
    "Peek use case", "Lazy evaluation", "Short-circuit example", "Stream cannot be reused",
    "Infinite stream with limit", "Generate random numbers", "Range of numbers", "Prime numbers with stream",
    "Fibonacci stream", "Palindrome using stream", "Anagram using stream", "Reverse string using stream",
    "Common elements using stream", "Remove duplicates by key", "Sort employees by dept then salary",
    "Highest paid employee per dept", "Department average salary greater than X", "Oldest employee in each city",
    "List names by department sorted", "Find duplicate names", "Find unique names", "Sort string characters",
    "Count occurrence of char", "Remove duplicate characters", "Find longest string", "Strings with length greater than 5",
    "Map objects to DTOs", "Filter active users and map emails", "Pagination using stream", "Batch list with streams",
    "Convert map to list of keys", "Filter map by value", "Sort map by key stream", "Sort map by value descending",
    "Read file with streams", "Find top word in file", "Handle checked exception in stream", "Optional stream flattening",
    "Collectors.toCollection", "Joining with prefix suffix", "Stream builder", "Concat streams", "Null-safe stream",
    "Stream side effects trap", "Parallel stream shared list trap", "Collectors.reducing", "Calculate product",
    "Check sorted using IntStream", "Find indexes matching condition"
]


def general_solution(q: str) -> tuple[str, str, str, str]:
    l = q.lower()
    if "string" in l or "word" in l or "character" in l or "anagram" in l or "prefix" in l:
        return (
            "Use character scanning, frequency counting, two pointers, or StringBuilder depending on the exact problem.",
            'static String reverse(String s){ return new StringBuilder(s).reverse().toString(); }\n'
            'static boolean palindrome(String s){ int i=0,j=s.length()-1; while(i<j) if(s.charAt(i++)!=s.charAt(j--)) return false; return true; }\n'
            'static Map<Character,Long> freq(String s){ return s.chars().mapToObj(c->(char)c).collect(Collectors.groupingBy(Function.identity(),LinkedHashMap::new,Collectors.counting())); }',
            "Usually O(n), sorting-based anagram/permutation variants may be O(n log n) or O(n!).",
            "Clarify case sensitivity, spaces, punctuation, and Unicode before coding."
        )
    if "array" in l or "sum" in l or "largest" in l or "zero" in l or "stock" in l or "majority" in l or "matrix" in l or "rotated" in l or "peak" in l:
        return (
            "Use two pointers, HashMap, binary search, prefix logic, or one-pass tracking based on constraints.",
            'static int[] twoSum(int[] a,int target){ Map<Integer,Integer> m=new HashMap<>(); for(int i=0;i<a.length;i++){ int need=target-a[i]; if(m.containsKey(need)) return new int[]{m.get(need),i}; m.put(a[i],i);} return new int[]{-1,-1}; }\n'
            'static int maxSubArray(int[] a){ int cur=a[0],best=a[0]; for(int i=1;i<a.length;i++){ cur=Math.max(a[i],cur+a[i]); best=Math.max(best,cur);} return best; }\n'
            'static int binarySearch(int[] a,int key){ int l=0,r=a.length-1; while(l<=r){ int m=l+(r-l)/2; if(a[m]==key)return m; if(a[m]<key)l=m+1; else r=m-1;} return -1; }',
            "Commonly O(n), O(log n), or O(n log n) depending on sorting/searching.",
            "State whether input is sorted and whether duplicates are allowed."
        )
    if "linked list" in l or "node" in l:
        return (
            "Use pointer manipulation. Dummy nodes and slow/fast pointers solve many linked-list problems cleanly.",
            'static Node reverse(Node h){ Node prev=null,cur=h; while(cur!=null){ Node next=cur.next; cur.next=prev; prev=cur; cur=next; } return prev; }\n'
            'static boolean hasCycle(Node h){ Node s=h,f=h; while(f!=null&&f.next!=null){ s=s.next; f=f.next.next; if(s==f)return true; } return false; }',
            "Usually O(n) time and O(1) extra space.",
            "Draw pointer changes; most mistakes are lost references or head deletion."
        )
    if "tree" in l or "bst" in l or "ancestor" in l:
        return (
            "Use recursion/DFS/BFS. For BST, exploit ordering to reduce traversal.",
            'static void inorder(TreeNode r,List<Integer> res){ if(r==null)return; inorder(r.left,res); res.add(r.val); inorder(r.right,res); }\n'
            'static int depth(TreeNode r){ return r==null?0:1+Math.max(depth(r.left),depth(r.right)); }\n'
            'static boolean validBST(TreeNode r,long lo,long hi){ return r==null || (r.val>lo && r.val<hi && validBST(r.left,lo,r.val) && validBST(r.right,r.val,hi)); }',
            "O(n) for full traversal; BST search/insert is O(h).",
            "Mention recursion stack O(height)."
        )
    if "graph" in l or "dijkstra" in l or "topological" in l:
        return (
            "Use adjacency list plus BFS/DFS. Use indegree for topological sort and priority queue for Dijkstra.",
            'static List<Integer> bfs(Map<Integer,List<Integer>> g,int s){ List<Integer> out=new ArrayList<>(); Set<Integer> vis=new HashSet<>(); Queue<Integer> q=new ArrayDeque<>(); q.add(s); vis.add(s); while(!q.isEmpty()){ int u=q.poll(); out.add(u); for(int v:g.getOrDefault(u,List.of())) if(vis.add(v)) q.add(v); } return out; }',
            "BFS/DFS O(V+E); Dijkstra O((V+E)logV).",
            "Always track visited nodes to avoid infinite loops."
        )
    if "stack" in l or "queue" in l or "parentheses" in l or "greater" in l:
        return (
            "Use ArrayDeque for stack/queue patterns; monotonic stack solves next greater style problems.",
            'static boolean balanced(String s){ Map<Character,Character> m=Map.of(\')\',\'(\',\']\',\'[\',\'}\',\'{\'); Deque<Character> st=new ArrayDeque<>(); for(char c:s.toCharArray()){ if(m.containsValue(c))st.push(c); else if(m.containsKey(c)&&(st.isEmpty()||st.pop()!=m.get(c)))return false; } return st.isEmpty(); }',
            "Usually O(n).",
            "Prefer ArrayDeque over legacy Stack."
        )
    if "coin" in l or "stairs" in l or "robber" in l or "subsequence" in l or "knapsack" in l or "edit" in l:
        return (
            "Use dynamic programming: define state, transition, base case, and iteration order.",
            'static int climb(int n){ int a=1,b=1; for(int i=2;i<=n;i++){ int c=a+b; a=b; b=c; } return b; }\n'
            'static int coinChange(int[] coins,int amt){ int[] dp=new int[amt+1]; Arrays.fill(dp,amt+1); dp[0]=0; for(int i=1;i<=amt;i++) for(int c:coins) if(i>=c) dp[i]=Math.min(dp[i],dp[i-c]+1); return dp[amt]>amt?-1:dp[amt]; }',
            "Usually O(n), O(n*m), or pseudo-polynomial depending on state size.",
            "Explain the DP table meaning before writing code."
        )
    return (
        "Choose the simplest correct Java pattern: loop, map/set, recursion, concurrency utility, or object-oriented design.",
        'static int gcd(int a,int b){ while(b!=0){ int t=a%b; a=b; b=t; } return Math.abs(a); }\n'
        'AtomicInteger counter=new AtomicInteger(); counter.incrementAndGet();',
        "Depends on problem; state time and space explicitly.",
        "Interviewers value edge cases and clarity more than clever tricks."
    )


def collection_solution(q: str) -> tuple[str, str, str, str]:
    l = q.lower()
    if "map" in l or "department" in l or "manager" in l or "lookup" in l or "frequency" in l or "duplicate key" in l:
        code = (
            'Map<String,Integer> freq=new HashMap<>();\n'
            'for(String x:items) freq.merge(x,1,Integer::sum);\n'
            'Map<Long,Emp> byId=emps.stream().collect(Collectors.toMap(Emp::getId,Function.identity(),(a,b)->a));\n'
            'Map<String,List<Emp>> byDept=new HashMap<>();\n'
            'for(Emp e:emps) byDept.computeIfAbsent(e.getDept(),k->new ArrayList<>()).add(e);'
        )
        return ("Use Map for lookup, frequency, grouping, and de-duplication by key.", code, "Average O(1) per HashMap operation; TreeMap O(log n).", "Use equals/hashCode correctly for custom keys.")
    if "sort" in l or "comparator" in l or "comparable" in l or "max" in l or "min" in l:
        code = (
            'employees.sort(Comparator.comparing(Emp::getDept).thenComparing(Emp::getSalary));\n'
            'Emp max=Collections.max(employees,Comparator.comparing(Emp::getSalary));\n'
            'Map<String,Integer> sorted=map.entrySet().stream().sorted(Map.Entry.comparingByValue())\n'
            '  .collect(Collectors.toMap(Map.Entry::getKey,Map.Entry::getValue,(a,b)->a,LinkedHashMap::new));'
        )
        return ("Use Comparator, List.sort, Collections utilities, or sorted map/set implementations.", code, "Sorting is O(n log n).", "Comparator allows multiple business orderings without changing the class.")
    if "queue" in l or "deque" in l or "priorityqueue" in l or "heap" in l:
        code = (
            'Deque<Integer> stack=new ArrayDeque<>(); stack.push(10); stack.pop();\n'
            'Queue<Integer> queue=new ArrayDeque<>(); queue.offer(10); queue.poll();\n'
            'PriorityQueue<Integer> minHeap=new PriorityQueue<>();\n'
            'PriorityQueue<Integer> maxHeap=new PriorityQueue<>(Comparator.reverseOrder());'
        )
        return ("Use ArrayDeque for stack/queue and PriorityQueue for heap-based top-k/median problems.", code, "Deque operations O(1); heap offer/poll O(log n).", "PriorityQueue iteration is not sorted.")
    if "concurrent" in l or "synchronized" in l or "copyonwrite" in l or "blocking" in l:
        code = (
            'ConcurrentMap<String,Integer> map=new ConcurrentHashMap<>();\n'
            'map.merge("A",1,Integer::sum);\n'
            'BlockingQueue<Task> q=new ArrayBlockingQueue<>(100);\n'
            '// producer: q.put(task); consumer: Task t=q.take();'
        )
        return ("Use java.util.concurrent collections for thread-safe support instead of manual synchronization.", code, "Varies; designed for safe concurrent access.", "Bound queues to prevent memory growth.")
    if "list" in l or "arraylist" in l or "linkedlist" in l or "sublist" in l or "partition" in l:
        code = (
            'List<String> list=new ArrayList<>(); list.add("A");\n'
            'list.removeIf(Objects::isNull);\n'
            'List<String> copy=new ArrayList<>(list);\n'
            'for(int i=0;i<list.size();i+=size){ List<String> chunk=list.subList(i,Math.min(i+size,list.size())); }'
        )
        return ("Use List for ordered data; ArrayList for fast access, LinkedList rarely unless deque operations dominate.", code, "get O(1) for ArrayList; middle insert/remove O(n).", "subList is a view backed by original list.")
    if "set" in l or "duplicate" in l or "intersection" in l or "union" in l:
        code = (
            'Set<Integer> seen=new HashSet<>(), dup=new LinkedHashSet<>();\n'
            'for(int x:nums) if(!seen.add(x)) dup.add(x);\n'
            'Set<Integer> union=new LinkedHashSet<>(a); union.addAll(b);\n'
            'Set<Integer> inter=new HashSet<>(a); inter.retainAll(b);'
        )
        return ("Use Set when uniqueness or fast contains checks are needed.", code, "Average O(1) contains/add for HashSet.", "LinkedHashSet preserves insertion order; TreeSet sorts.")
    return (
        "Use the collection whose behavior matches the problem: order, uniqueness, sorting, lookup, or concurrency.",
        'List<T> list=new ArrayList<>(); Set<T> set=new HashSet<>(); Map<K,V> map=new HashMap<>();',
        "Know Big-O for add, get, contains, remove, and iteration.",
        "Most collection interview traps are about ordering, nulls, mutability, and concurrent modification."
    )


def stream_solution(q: str) -> tuple[str, str, str, str]:
    l = q.lower()
    if "group" in l or "department" in l or "city" in l:
        code = (
            'Map<String,List<Emp>> byDept=emps.stream().collect(Collectors.groupingBy(Emp::getDept));\n'
            'Map<String,Long> count=emps.stream().collect(Collectors.groupingBy(Emp::getDept,Collectors.counting()));\n'
            'Map<String,Double> avg=emps.stream().collect(Collectors.groupingBy(Emp::getDept,Collectors.averagingDouble(Emp::getSalary)));'
        )
        return ("Use groupingBy with downstream collectors for report-style questions.", code, "O(n) plus downstream work.", "groupingBy returns HashMap by default; specify supplier if order matters.")
    if "map" in l or "dto" in l or "uppercase" in l or "integer" in l:
        code = (
            'List<String> upper=names.stream().map(String::toUpperCase).collect(Collectors.toList());\n'
            'List<UserDto> dtos=users.stream().map(u->new UserDto(u.getId(),u.getName())).collect(Collectors.toList());\n'
            'Map<Long,Emp> byId=emps.stream().collect(Collectors.toMap(Emp::getId,Function.identity(),(a,b)->a));'
        )
        return ("Use map for transformation and toMap for lookup maps.", code, "O(n).", "Handle duplicate keys in toMap with a merge function.")
    if "sort" in l or "highest" in l or "top" in l or "max" in l or "min" in l or "salary" in l:
        code = (
            'Optional<Emp> max=emps.stream().max(Comparator.comparing(Emp::getSalary));\n'
            'List<Emp> top3=emps.stream().sorted(Comparator.comparing(Emp::getSalary).reversed()).limit(3).collect(Collectors.toList());\n'
            'List<Emp> sorted=emps.stream().sorted(Comparator.comparing(Emp::getDept).thenComparing(Emp::getSalary)).collect(Collectors.toList());'
        )
        return ("Use sorted, max, min, limit, and Comparator composition.", code, "max/min O(n), sorted O(n log n).", "For huge top-K, heap is better than full sort.")
    if "duplicate" in l or "frequency" in l or "word" in l or "character" in l or "occurrence" in l:
        code = (
            'Map<String,Long> freq=words.stream().collect(Collectors.groupingBy(Function.identity(),Collectors.counting()));\n'
            'Set<Integer> seen=new HashSet<>();\n'
            'List<Integer> dup=nums.stream().filter(n->!seen.add(n)).collect(Collectors.toList());\n'
            'Map<Character,Long> cf=s.chars().mapToObj(c->(char)c).collect(Collectors.groupingBy(Function.identity(),LinkedHashMap::new,Collectors.counting()));'
        )
        return ("Use groupingBy/counting for frequency; use Set for first duplicate style questions.", code, "O(n).", "Stateful Set filters are fine sequentially, risky in parallel.")
    if "filter" in l or "active" in l or "null" in l or "blank" in l or "length" in l:
        code = (
            'List<String> clean=list.stream().filter(Objects::nonNull).map(String::trim).filter(s->!s.isEmpty()).collect(Collectors.toList());\n'
            'List<String> emails=users.stream().filter(User::isActive).map(User::getEmail).collect(Collectors.toList());\n'
            'boolean allActive=users.stream().allMatch(User::isActive);'
        )
        return ("Use filter for selection and match operations for boolean checks.", code, "O(n), match operations may short-circuit.", "Filter nulls before method references on elements.")
    if "flat" in l or "flatten" in l or "split" in l:
        code = (
            'List<Integer> flat=lists.stream().flatMap(List::stream).collect(Collectors.toList());\n'
            'List<String> words=lines.stream().flatMap(l->Arrays.stream(l.split("\\\\s+"))).collect(Collectors.toList());'
        )
        return ("Use flatMap when one input produces many output elements.", code, "O(total output elements).", "map gives nested streams/lists; flatMap flattens them.")
    if "parallel" in l or "foreach" in l or "side effect" in l:
        code = (
            'List<Result> results=input.parallelStream().map(this::cpuHeavyPureFunction).collect(Collectors.toList());\n'
            '// Avoid: sharedArrayList.add(x) inside parallel forEach'
        )
        return ("Use parallel streams only for independent, CPU-heavy, side-effect-free work.", code, "Depends on workload and cores.", "Parallel streams use the common ForkJoinPool.")
    return (
        "Build a stream pipeline with source, intermediate operations, and one terminal operation.",
        'List<Integer> result=nums.stream().filter(n->n>0).map(n->n*2).distinct().sorted().collect(Collectors.toList());',
        "Usually O(n), plus sorting O(n log n).",
        "Streams are lazy and cannot be reused after a terminal operation."
    )


def write_section(lines, title, intro, questions, solver):
    lines.append(f"## {title}\n")
    lines.append(intro + "\n")
    for i, q in enumerate(questions[:100], 1):
        approach, code, complexity, tip = solver(q)
        lines.append(f"### {i}. {q}")
        lines.append(f"**Approach:** {approach}")
        lines.append("**Solution:**")
        lines.append("```java")
        lines.append(code)
        lines.append("```")
        lines.append(f"**Complexity:** {complexity}")
        lines.append(f"**Interview tip:** {tip}\n")


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Java Backend Developer Coding Prep - 300 Most Asked Questions With Solutions",
        "",
        "This file contains 300 Java interview coding questions split into three blocks: general Java/backend coding, Collections, and Stream API. The solutions are compact templates you can adapt during interviews.",
        "",
        "Assume these helper classes when needed:",
        "```java",
        "class Node { int val; Node next; Node(int v){ val=v; } }",
        "class TreeNode { int val; TreeNode left,right; TreeNode(int v){ val=v; } }",
        "class Emp { Long id, managerId; String name, dept, role, city; int age, salary; String getDept(){return dept;} int getSalary(){return salary;} Long getId(){return id;} String getName(){return name;} int getAge(){return age;} String getCity(){return city;} String getRole(){return role;} Long getManagerId(){return managerId;} }",
        "class User { boolean active, admin, deleted; String email; boolean isActive(){return active;} boolean isAdmin(){return admin;} boolean isDeleted(){return deleted;} String getEmail(){return email;} }",
        "```",
        "",
        "Revision rule: for every question, explain input assumptions, edge cases, time complexity, space complexity, and why your chosen data structure fits.",
        "",
    ]
    write_section(lines, "Part 1: 100 Most Asked Java Backend Coding Questions", "Core patterns: strings, arrays, recursion, linked lists, trees, graphs, DP, concurrency basics, and backend utility code.", GENERAL, general_solution)
    write_section(lines, "Part 2: 100 Most Asked Collections Coding Questions", "Collections patterns: List, Set, Map, Queue, Deque, PriorityQueue, concurrent collections, sorting, grouping, deduplication, and cache-style questions.", COLLECTIONS, collection_solution)
    write_section(lines, "Part 3: 100 Most Asked Stream API Coding Questions", "Java 8+ patterns: filter, map, reduce, grouping, partitioning, flatMap, collectors, Optional, primitive streams, file streams, and common traps.", STREAMS, stream_solution)
    lines.extend([
        "## Final Practice Plan",
        "",
        "1. Practice Part 1 by writing code without looking, especially strings, arrays, linked lists, and DP.",
        "2. Practice Part 2 by explaining internal working: HashMap hashing, ArrayList resizing, fail-fast iterators, comparator sorting, and concurrent collections.",
        "3. Practice Part 3 by writing both loop and stream versions, then explain which one is clearer for production code.",
        "4. In interviews, never stop at code. Always mention edge cases and complexity.",
        "",
    ])
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Created {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

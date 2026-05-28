from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = Path(r"N:\optimization.docx")
BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
INK = RGBColor(25, 42, 62)
MUTED = RGBColor(82, 91, 103)
LIGHT_BLUE = "E8EEF5"
LIGHT_GRAY = "F2F4F7"
BORDER = "C6D1DE"
TABLE_DXA = 9360
TABLE_INDENT_DXA = 120


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths_dxa, indent_dxa=TABLE_INDENT_DXA):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:type"), "dxa")
    tbl_w.set(qn("w:w"), str(sum(widths_dxa)))

    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:type"), "dxa")
    tbl_ind.set(qn("w:w"), str(indent_dxa))

    grid_cols = tbl.tblGrid.gridCol_lst
    for idx, width in enumerate(widths_dxa):
        if idx < len(grid_cols):
            grid_cols[idx].set(qn("w:w"), str(width))
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            cell.width = Inches(widths_dxa[idx] / 1440)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:type"), "dxa")
            tc_w.set(qn("w:w"), str(widths_dxa[idx]))
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_table_borders(table, color=BORDER):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def mark_header_row(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = tr_pr.find(qn("w:tblHeader"))
    if tbl_header is None:
        tbl_header = OxmlElement("w:tblHeader")
        tr_pr.append(tbl_header)
    tbl_header.set(qn("w:val"), "true")


def font_run(run, size=None, color=None, bold=None, italic=None, name="Calibri"):
    run.font.name = name
    r_fonts = run._element.get_or_add_rPr().rFonts
    r_fonts.set(qn("w:ascii"), name)
    r_fonts.set(qn("w:hAnsi"), name)
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def format_paragraph(paragraph, before=0, after=6, line=1.25):
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.space_after = Pt(after)
    paragraph.paragraph_format.line_spacing = line


def add_body(doc, text, bold_lead=None):
    p = doc.add_paragraph()
    format_paragraph(p)
    if bold_lead and text.startswith(bold_lead):
        lead = p.add_run(bold_lead)
        font_run(lead, bold=True, color=INK)
        rest = p.add_run(text[len(bold_lead):])
        font_run(rest, color=INK)
    else:
        run = p.add_run(text)
        font_run(run, color=INK)
    return p


def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    format_paragraph(p, after=4)
    run = p.add_run(text)
    font_run(run, color=INK)
    return p


def add_number(doc, text):
    p = doc.add_paragraph(style="List Number")
    format_paragraph(p, after=4)
    run = p.add_run(text)
    font_run(run, color=INK)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    run = p.add_run(text)
    font_run(run, color=BLUE if level < 3 else DARK_BLUE, bold=True)
    return p


def add_table(doc, headers, rows, widths_dxa):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for idx, header in enumerate(headers):
        p = hdr[idx].paragraphs[0]
        format_paragraph(p, after=0, line=1.08)
        run = p.add_run(header)
        font_run(run, bold=True, color=INK, size=9.5)
        set_cell_shading(hdr[idx], LIGHT_BLUE)
    mark_header_row(table.rows[0])
    for row in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            p = cells[idx].paragraphs[0]
            format_paragraph(p, after=0, line=1.08)
            run = p.add_run(value)
            font_run(run, color=INK, size=9.2)
    set_table_geometry(table, widths_dxa)
    set_table_borders(table)
    doc.add_paragraph()
    return table


def add_callout(doc, title, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    cell = table.cell(0, 0)
    set_cell_shading(cell, LIGHT_GRAY)
    set_cell_margins(cell, top=120, start=160, bottom=120, end=160)
    p = cell.paragraphs[0]
    format_paragraph(p, after=2, line=1.15)
    title_run = p.add_run(title + " ")
    font_run(title_run, bold=True, color=DARK_BLUE)
    text_run = p.add_run(text)
    font_run(text_run, color=INK)
    set_table_geometry(table, [TABLE_DXA])
    set_table_borders(table, color="D7E0EA")
    doc.add_paragraph()


def add_footer(section):
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    footer_run = footer.add_run("Optimization reference guide")
    font_run(footer_run, size=8.5, color=MUTED)


def apply_styles(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)
    add_footer(section)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    title = doc.styles["Title"]
    title.font.name = "Calibri"
    title.font.size = Pt(26)
    title.font.bold = True
    title.font.color.rgb = INK
    title.paragraph_format.space_after = Pt(8)

    for style_name, size, before, after, color in (
        ("Heading 1", 16, 18, 10, BLUE),
        ("Heading 2", 13, 14, 7, BLUE),
        ("Heading 3", 12, 10, 5, DARK_BLUE),
    ):
        style = doc.styles[style_name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.15


def add_masthead(doc):
    kicker = doc.add_paragraph()
    format_paragraph(kicker, after=2)
    kicker_run = kicker.add_run("Production Engineering Reference Guide")
    font_run(kicker_run, size=10, color=BLUE, bold=True)

    title = doc.add_paragraph(style="Title")
    title_run = title.add_run("RESTful API and Microservices Optimization")
    font_run(title_run, size=26, color=INK, bold=True)

    subtitle = doc.add_paragraph()
    format_paragraph(subtitle, after=12, line=1.15)
    subtitle_run = subtitle.add_run(
        "Concept catalog, production decision guide, scenario playbook, and verification checklist"
    )
    font_run(subtitle_run, size=13, color=MUTED)

    rows = [
        ("Purpose", "Improve latency, throughput, reliability, efficiency, and operability in real production systems."),
        ("Audience", "API developers, backend engineers, SREs, platform engineers, tech leads, and architects."),
        ("Updated", date.today().strftime("%B %d, %Y")),
        ("Scope", "RESTful APIs, service-to-service interactions, data paths, runtime infrastructure, and operational feedback loops."),
    ]
    table = doc.add_table(rows=0, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    for label, value in rows:
        cells = table.add_row().cells
        p0 = cells[0].paragraphs[0]
        format_paragraph(p0, after=0, line=1.08)
        font_run(p0.add_run(label), bold=True, color=DARK_BLUE, size=9.5)
        p1 = cells[1].paragraphs[0]
        format_paragraph(p1, after=0, line=1.08)
        font_run(p1.add_run(value), color=INK, size=9.5)
        set_cell_shading(cells[0], LIGHT_BLUE)
    set_table_geometry(table, [2200, 7160])
    set_table_borders(table)
    doc.add_paragraph()


def build_document():
    doc = Document()
    apply_styles(doc)
    add_masthead(doc)

    add_callout(
        doc,
        "Core rule:",
        "Do not optimize by folklore. Measure the user-visible symptom, identify the bottleneck, change one dominant constraint at a time, and keep a rollback path.",
    )

    add_heading(doc, "1. What performance means in production")
    add_body(
        doc,
        "Optimization is not only making one request faster. A production REST API or microservice system is better when it meets user and business objectives under realistic load with predictable cost and controlled failure behavior."
    )
    add_table(
        doc,
        ["Dimension", "Meaning", "Best production signal"],
        [
            ("Latency", "Time for a request or workflow to complete.", "p50 plus tail percentiles such as p95 and p99 by endpoint and dependency."),
            ("Throughput", "Useful work completed per unit time.", "Requests, messages, jobs, or business transactions per second."),
            ("Reliability", "Ability to serve correct results despite faults.", "Availability, error rate, timeout rate, retry amplification, SLO compliance."),
            ("Efficiency", "Resources consumed for useful work.", "CPU, memory, network, storage I/O, database load, cloud cost per transaction."),
            ("Scalability", "Behavior as demand and data volume grow.", "Headroom, saturation, queue depth, autoscaling response, data growth curves."),
            ("Operability", "How easily the system can be understood and changed.", "Trace coverage, dashboards, alert quality, rollback speed, incident recovery."),
        ],
        [1500, 4100, 3760],
    )
    add_body(
        doc,
        "A fast endpoint that causes downstream overload, stale correctness failures, noisy retries, or a cost spike is not a successful optimization.",
    )

    add_heading(doc, "2. Optimization workflow: the order matters")
    workflow = [
        "Define the user journey and SLO: endpoint or workflow, target latency, tolerated errors, freshness, and cost guardrails.",
        "Measure a baseline under representative traffic, payload sizes, data cardinality, cache state, regions, and dependency health.",
        "Break latency into layers: client and edge, gateway, service code, network hops, cache, database, remote services, queues, and serialization.",
        "Find the limiting resource: CPU, memory, locks, connection pools, database I/O, network bandwidth, third-party quota, queue workers, or architecture.",
        "Choose the smallest high-leverage fix, validate correctness, load-test it, release gradually, and compare before versus after.",
        "Keep the feedback loop: dashboards, tracing, capacity reviews, incident learnings, and regression tests for performance-sensitive paths.",
    ]
    for step in workflow:
        add_number(doc, step)

    add_heading(doc, "3. RESTful API optimization catalog")
    add_body(
        doc,
        "The API contract controls how much work the system must do per call. Good REST design reduces avoidable bytes, round trips, ambiguity, and contention before server tuning begins."
    )
    add_table(
        doc,
        ["Concept", "What it improves", "Best case to use", "Watch out for"],
        [
            ("Resource-oriented endpoints", "Predictable contracts and cacheable semantics.", "Public and internal APIs where clients operate on stable business resources.", "Do not force chatty CRUD if the workflow needs an async command or composed read."),
            ("HTTP method semantics", "Safety, idempotency, retries, intermediaries.", "GET for reads; PUT/DELETE or idempotency keys where retry safety matters.", "Incorrect semantics break caches, retries, and client expectations."),
            ("Pagination", "Bounded response size and database work.", "Collections that can grow beyond small pages.", "Offset pagination degrades on deep pages and can shift under writes."),
            ("Cursor or keyset pagination", "Stable large-list scans and lower deep-page cost.", "Feeds, timelines, audit events, large ordered datasets.", "Requires deterministic ordering and opaque cursor handling."),
            ("Filtering and sorting", "Less transferred data and fewer client-side scans.", "Search/list endpoints with common predicates.", "Only expose predicates you can index or protect with limits."),
            ("Field projection / sparse fields", "Smaller payload and serialization cost.", "Mobile, bandwidth-sensitive, and wide resource responses.", "Over-customization complicates caches and authorization checks."),
            ("Representation choice", "CPU and bytes.", "JSON for interoperability; compact formats internally when profiling proves serialization cost.", "Binary formats can hurt debuggability and public compatibility."),
            ("Compression", "Network transfer time and egress.", "Text payloads large enough to benefit over slower links.", "Compression burns CPU; avoid for tiny or already-compressed payloads."),
            ("Conditional requests", "Avoid retransmitting unchanged representations.", "Read-heavy resources with validators such as ETag and Last-Modified.", "Validators must reflect the representation clients receive."),
            ("Cache-Control design", "Origin load, latency, and edge hit rate.", "Read-heavy responses with explicit freshness and privacy rules.", "Never cache sensitive or rapidly mutable data accidentally."),
            ("Batching", "Round trips and per-request overhead.", "Many small independent operations with bounded batch size.", "Large batches increase tail latency, partial failure complexity, and fairness issues."),
            ("Async long-running operations", "Request thread occupancy and timeout risk.", "Exports, reports, media work, and slow cross-service workflows.", "Expose status, cancellation, idempotency, and failure reporting."),
            ("Idempotency keys", "Safe client retries for creates and commands.", "Payments, orders, provisioning, webhook consumers.", "Store outcome semantics carefully and bound retention."),
            ("Rate limits and quotas", "Protection and fairness.", "Public APIs, tenant isolation, bursty clients, costly endpoints.", "Return useful limit signals and avoid surprising trusted internal flows."),
            ("Versioning and compatibility", "Change safety and client longevity.", "Published contracts with independent deploy cycles.", "Version sprawl can become operational drag."),
        ],
        [1850, 2050, 2900, 2560],
    )

    add_heading(doc, "4. Request path and transport concepts")
    transport_points = [
        ("Connection reuse and pooling", "Use keep-alive, HTTP client pools, database pools, and bounded connection counts to avoid handshake and connection storm overhead.", "Best when dependencies are called frequently."),
        ("HTTP/2 or modern protocol support", "Multiplexing can reduce head-of-line effects at the application layer and improve concurrent request use of connections.", "Best for many concurrent calls across compatible clients, gateways, and services."),
        ("Timeout budgets", "Assign deadlines for the whole workflow and shorter per-hop timeouts so failure returns before resources pile up.", "Best for every remote call in production."),
        ("Cancellation propagation", "Stop work after callers disconnect or deadlines expire.", "Best for expensive reads, fan-out calls, and queued work."),
        ("TLS and auth overhead", "Reuse validated tokens, avoid repeated key fetches, cache JWKS safely, and profile policy checks.", "Best when authentication or authorization appears in traces."),
        ("API gateway and edge", "Centralize routing, auth enforcement, quotas, caching, compression, and request normalization where appropriate.", "Best for external traffic and multi-client policy consistency."),
    ]
    for title, text, use in transport_points:
        add_body(doc, f"{title}: {text} {use}", bold_lead=f"{title}:")

    add_heading(doc, "5. Microservice architecture optimization catalog")
    add_table(
        doc,
        ["Concept", "Performance role", "Best case to use", "Trade-off"],
        [
            ("Service boundary quality", "Limits cross-service chatter and ownership confusion.", "Split by cohesive business capability and data ownership.", "Over-splitting creates latency chains and operational burden."),
            ("Reduce synchronous fan-out", "Cuts tail-latency multiplication.", "Hot request paths calling many downstream services.", "Aggregation can centralize logic if boundaries are poor."),
            ("Backend-for-frontend / aggregation", "Shapes reads for a client in fewer calls.", "Mobile/UI views needing data from several services.", "Avoid hiding a large distributed join behind one endpoint."),
            ("Asynchronous messaging", "Decouples producers and absorbs bursts.", "Events, notifications, side effects, eventual workflows.", "Requires idempotency, ordering decisions, DLQs, and observability."),
            ("CQRS / read models", "Optimizes heavy reads separately from writes.", "Dashboards, feeds, search-heavy views, aggregate views.", "Read model freshness and rebuild complexity."),
            ("Saga or workflow orchestration", "Coordinates distributed changes without one giant transaction.", "Long-running multi-service business processes.", "Compensation and state visibility need design."),
            ("Database-per-service", "Avoids shared-write coupling.", "Independent service ownership and scaling.", "Cross-service reporting needs events or read models."),
            ("Caching near ownership", "Avoids repeated expensive computation or remote reads.", "Read-heavy stable data with clear invalidation.", "Stale or inconsistent cache behavior can be worse than latency."),
            ("Bulkheads", "Contain resource failure domains.", "Separate pools for critical versus noncritical work.", "Poor sizing can strand capacity."),
            ("Circuit breakers", "Fail fast around unhealthy dependencies.", "Remote dependencies with repeated failure or timeout storms.", "They are not a substitute for fixing capacity or correctness."),
            ("Load shedding", "Protects core work during overload.", "Degraded mode when saturation threatens total collapse.", "Needs priority policy and user-visible behavior."),
            ("Backpressure", "Prevents unbounded queues and memory growth.", "Streaming, consumers, async pipelines, worker pools.", "Too aggressive limits can lower throughput."),
        ],
        [1900, 2300, 2900, 2260],
    )

    add_heading(doc, "6. Data path optimization")
    add_body(
        doc,
        "Most API latency eventually becomes data latency. Optimize the query plan and data movement before scaling compute blindly."
    )
    data_points = [
        "Choose indexes from actual predicates, joins, sort order, and cardinality. Validate with query plans and production-like data.",
        "Eliminate N+1 query patterns with eager loading, joins, set-based queries, or carefully shaped repository calls.",
        "Limit rows and columns early. Avoid fetching full objects when the endpoint returns a summary.",
        "Use connection pools with sane caps, timeouts, and leak detection. More connections can overload a database instead of helping.",
        "Separate hot reads when justified: replicas, caches, materialized views, search indexes, or precomputed aggregates.",
        "Partition or shard only when a single store cannot meet size, isolation, or throughput requirements with simpler measures.",
        "Treat transactions as short critical sections. Avoid remote calls while holding database locks.",
        "Use optimistic concurrency or explicit conflict handling when contention and correctness demand it.",
        "Apply cache-aside, write-through, write-behind, refresh-ahead, or CDN caching only when freshness and invalidation behavior are defined.",
    ]
    for item in data_points:
        add_bullet(doc, item)

    add_heading(doc, "7. Resilience techniques that protect performance")
    add_table(
        doc,
        ["Technique", "Best case", "Production guidance"],
        [
            ("Timeout", "Any remote dependency.", "Make deadline budgets explicit; timeout after useful work can still waste resources."),
            ("Retry with exponential backoff and jitter", "Transient failure on retry-safe operations.", "Retry fewer times, later, and only where idempotency or deduplication is clear."),
            ("Hedged request", "Rare tail spikes on safe reads with spare capacity.", "Use carefully; duplicate load can amplify an incident."),
            ("Circuit breaker", "Dependency is repeatedly failing or timing out.", "Fail fast, probe recovery, and expose breaker state in telemetry."),
            ("Fallback / degradation", "Noncritical enrichments or optional features.", "Prefer explicit partial responses or stale-safe data over silent wrongness."),
            ("Bulkhead", "Critical and noncritical work share a process.", "Separate queues, pools, concurrency limits, or service instances."),
            ("Queue limit", "Bursts exceed worker capacity.", "Bound wait time and memory; reject or defer predictably."),
            ("Dead-letter handling", "Poison async messages.", "Preserve evidence and recovery path; do not loop forever."),
        ],
        [2100, 2950, 4310],
    )

    add_heading(doc, "8. Runtime and infrastructure optimization")
    runtime_points = [
        ("Right-size resources", "Set CPU and memory requests/limits from measured behavior, not guesses.", "Best for container scheduling, cost control, and avoiding noisy throttling."),
        ("Autoscaling", "Scale on a signal that tracks demand or saturation: CPU for CPU-bound work, queue depth or concurrency for workers, and custom metrics when needed.", "Best after each replica can do useful work efficiently."),
        ("Concurrency tuning", "Size thread pools, async workers, event loops, connection pools, and semaphores together.", "Best when traces show queueing or context-switch overhead."),
        ("Garbage collection and allocation", "Reduce needless allocations and large object churn only after profiling.", "Best for managed runtimes with GC pauses or CPU pressure."),
        ("Warm starts", "Preload hot code paths, connection pools, caches, or models carefully.", "Best when cold starts distort p95 or p99."),
        ("Placement and locality", "Keep chatty services and data near each other; minimize cross-region calls on hot paths.", "Best when network hop latency dominates."),
        ("Static assets and CDN", "Serve cacheable public bytes near users.", "Best for assets, public catalog reads, and download-heavy flows."),
        ("Feature flags and kill switches", "Disable expensive optional work during incidents.", "Best for guarded rollout and overload response."),
    ]
    for title, text, use in runtime_points:
        add_body(doc, f"{title}: {text} {use}", bold_lead=f"{title}:")

    add_heading(doc, "9. Observability, testing, and release controls")
    add_table(
        doc,
        ["Practice", "Use it for", "What good looks like"],
        [
            ("RED metrics", "Request-driven services.", "Rate, errors, and duration split by route, status class, tenant or priority where safe."),
            ("USE metrics", "Resource constraints.", "Utilization, saturation, and errors for CPU, memory, disk, network, pools, queues."),
            ("Distributed tracing", "Cross-service latency diagnosis.", "Spans carry deadlines, dependency timing, retries, cache result, and correlation IDs."),
            ("Structured logs", "Forensics and rare branches.", "Sampled or bounded logs with request context, not payload leaks."),
            ("Continuous profiling", "CPU, memory, locks, allocation hotspots.", "Evidence before micro-optimizations."),
            ("Load test", "Expected peak and capacity.", "Representative data, cache state, auth path, and dependencies."),
            ("Stress test", "Breaking point and failure mode.", "Know saturation signals and whether degradation is controlled."),
            ("Soak test", "Leaks and long-run drift.", "Stable memory, pools, disk, and queues over hours or days."),
            ("Spike test", "Sudden burst behavior.", "Autoscaling, queues, limits, and recovery stay predictable."),
            ("Canary and rollback", "Release risk.", "Compare key percentiles, errors, saturation, and business metrics before widening traffic."),
        ],
        [2050, 2780, 4530],
    )

    add_heading(doc, "10. Scenario playbook: best technique by symptom")
    add_table(
        doc,
        ["Scenario", "Start with", "Best-fit techniques", "Avoid"],
        [
            ("Large list endpoint is slow", "Payload, query plan, page depth.", "Pagination, filtering, projection, keyset cursor, index sort/filter path, cache if freshness allows.", "Returning the whole collection or adding replicas before bounding work."),
            ("Read-heavy catalog or metadata API", "Freshness and privacy rules.", "Cache-Control, CDN or gateway cache, ETag validation, cache-aside for origin data.", "Caching personalized data with shared policy."),
            ("p99 latency climbs during dependency slowness", "Trace fan-out and timeout budget.", "Deadline propagation, fewer sync hops, timeout, bounded retry, circuit breaker, fallback.", "Retries at every layer."),
            ("Mobile clients spend time downloading JSON", "Payload bytes and field use.", "Sparse fields, summary resources, compression, pagination, client-specific aggregation.", "One giant object graph for convenience."),
            ("Database CPU is hot", "Top queries and plans.", "Indexes, query shaping, batching set-based reads, eliminate N+1, cache hot reads, read models.", "Increasing app replicas until the database fails harder."),
            ("Bursty async work backs up", "Arrival rate, worker service time, queue age.", "Backpressure, bounded queues, worker autoscaling, idempotent consumers, DLQ, priority separation.", "Unbounded retries and unbounded queue memory."),
            ("Checkout or provisioning must survive retry", "Duplicate request risk.", "Idempotency key, dedupe store, outbox/event handoff, saga state, clear status endpoint.", "Assuming clients will never retry."),
            ("One tenant harms others", "Per-tenant cost and saturation.", "Quotas, concurrency limits, bulkheads, partitioning/isolation, priority scheduling.", "Global averages that hide noisy-neighbor damage."),
            ("Cross-region latency dominates", "Network hop map.", "Data/service locality, edge cache, async replication or workflows, regional reads.", "Synchronous cross-region chatter on every request."),
            ("Cold deploy causes latency spikes", "Startup and warm path.", "Readiness probes, warmup, gradual traffic shift, pooled connection readiness, canary.", "Sending full traffic before dependencies and caches are ready."),
        ],
        [1900, 2100, 3600, 1760],
    )

    add_heading(doc, "11. Minor concepts that still matter")
    minor = [
        ("Serialization hotspots", "Measure JSON mapping, reflection, date formatting, and object allocation when CPU traces point there."),
        ("Header size", "Large cookies, tokens, and verbose metadata increase bytes and proxy work."),
        ("Validation order", "Reject invalid or unauthorized work early, but preserve security and audit requirements."),
        ("Payload limits", "Cap request bodies, page sizes, batch sizes, recursion depth, and expensive query combinations."),
        ("ETag strength", "Use strong versus weak validators deliberately based on representation equality needs."),
        ("Cache stampede control", "Use request coalescing, jittered TTLs, stale-while-revalidate patterns, or locks where hot misses stampede origin."),
        ("Negative caching", "Cache safe not-found or empty results briefly when repeated misses are expensive."),
        ("Hot keys", "Detect skew in caches, databases, partitions, and queues; isolate or spread load when one key dominates."),
        ("Priority lanes", "Protect interactive and critical work from bulk exports and background tasks."),
        ("Graceful shutdown", "Drain requests and messages so deploys do not create retries and duplicate work."),
        ("Schema evolution", "Additive change, tolerant readers, and event versioning reduce rollout stalls."),
        ("Observability cost", "Sampling, cardinality control, and payload redaction keep telemetry useful and affordable."),
    ]
    for title, text in minor:
        add_body(doc, f"{title}: {text}", bold_lead=f"{title}:")

    add_heading(doc, "12. Production anti-patterns")
    anti_patterns = [
        "Optimizing average latency while ignoring p95, p99, queueing, and failure recovery.",
        "Microservices that synchronously call a long chain of other microservices for every request.",
        "Retries without idempotency, jitter, budgets, or downstream capacity awareness.",
        "A cache with no freshness, invalidation, privacy, or failure policy.",
        "Endpoints that return unlimited rows or let clients request arbitrarily expensive filters.",
        "Scaling application pods while the real bottleneck is a lock, database query, connection pool, or third-party quota.",
        "Using shared databases as a shortcut that couples services and turns local changes into global contention.",
        "Treating dashboards as proof when no trace, profile, or load test explains the bottleneck.",
    ]
    for item in anti_patterns:
        add_bullet(doc, item)

    add_heading(doc, "13. Practical checklist")
    checklist = [
        "SLO and workload are written down for the API or workflow.",
        "Top endpoints have p50, p95, p99, error, saturation, and dependency breakdowns.",
        "Remote calls have deadlines, bounded retries, retry safety, and cancellation where applicable.",
        "List endpoints have limits, pagination, filter controls, and tested query plans.",
        "Caches have owner, key, TTL/freshness, invalidation, privacy, warmup, and failure behavior.",
        "Database queries avoid N+1 patterns and use indexes validated against realistic data.",
        "Queues, pools, threads, and concurrency have explicit bounds.",
        "Autoscaling uses a signal tied to the bottleneck and has been tested under burst and recovery.",
        "Traces show cache hit/miss, retry count, downstream timing, and important workflow steps.",
        "Canary, rollback, alerts, runbooks, and overload degradation are ready before the change ships broadly.",
    ]
    for item in checklist:
        add_bullet(doc, item)

    add_heading(doc, "14. Selected official references")
    add_body(
        doc,
        "Use these as primary references when turning this guide into implementation standards for a specific stack."
    )
    refs = [
        "IETF RFC 9110: HTTP Semantics.",
        "IETF RFC 9111: HTTP Caching.",
        "Microsoft Azure Architecture Center: Web API design best practices and web API implementation guidance.",
        "Microsoft Azure Architecture Center: Retry, circuit breaker, bulkhead, throttling, and API gateway patterns.",
        "Kubernetes documentation: Horizontal Pod Autoscaling.",
        "OpenTelemetry documentation: traces, metrics, logs, and semantic conventions.",
        "Google Site Reliability Engineering guidance: monitoring distributed systems and the four golden signals.",
        "AWS Well-Architected Framework: Performance Efficiency pillar.",
    ]
    for ref in refs:
        add_bullet(doc, ref)

    add_heading(doc, "15. Closing heuristic")
    add_callout(
        doc,
        "Choose by constraint:",
        "If bytes dominate, shape and cache representations. If data work dominates, fix queries and access patterns. If waiting dominates, reduce remote hops and contention. If overload dominates, bound work, apply backpressure, and degrade deliberately. If uncertainty dominates, instrument first.",
    )
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(build_document())

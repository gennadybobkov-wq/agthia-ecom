"""Agthia E-commerce Hub Toolkit — 4 governance-level tools in one app.

Demo for Head of E-commerce interview.
All data is fictional/illustrative. Not affiliated with Agthia Group.
"""

import json, pathlib, textwrap, io
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from demo_data import (
    PLATFORMS, BRANDS, SCORECARD_DATA, JBP_TARGETS, JBP_PERIODS,
    COMMERCIAL_CALENDAR, PAST_QBR_ACTIONS, EVAL_CRITERIA, PLATFORM_PROFILES,
)

# ── config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="Agthia E-com Hub Toolkit", layout="wide", page_icon="📊")

PRODUCTS = json.loads(pathlib.Path("sample_products.json").read_text())
SKU_MAP = {f"{p['sku_id']} — {p['brand']} {p['name']}": p for p in PRODUCTS}

HAS_LLM = False
try:
    if st.secrets.get("ANTHROPIC_API_KEY"):
        import anthropic
        HAS_LLM = True
except Exception:
    pass

BRAND_NAMES = [b["name"] for b in BRANDS]

# ── sidebar navigation ─────────────────────────────────────────────────
st.sidebar.title("E-com Hub Toolkit")
st.sidebar.caption("Agthia Group — Demo")
page = st.sidebar.radio("Select tool", [
    "1. JBP Prep Kit",
    "2. Cross-Platform Scorecard",
    "3. Platform Evaluator",
    "4. Listing Quality Checker",
])
st.sidebar.markdown("---")
st.sidebar.markdown("*Built by Gennady Bobkov*")
st.sidebar.markdown("*Demo — not affiliated with Agthia*")


# ════════════════════════════════════════════════════════════════════════
# PAGE 1 — JBP PREP KIT
# ════════════════════════════════════════════════════════════════════════
if page.startswith("1"):
    st.title("JBP Prep Kit")
    st.markdown("Generate a complete QBR / Joint Business Planning pack for a platform meeting in seconds.")

    col_brand, col_platform, col_period = st.columns(3)
    with col_brand:
        brand = st.selectbox("Brand", BRAND_NAMES)
    with col_platform:
        platform = st.selectbox("Platform", PLATFORMS)
    with col_period:
        period = st.selectbox("Review period", JBP_PERIODS)

    key = (brand, platform)
    has_data = brand in SCORECARD_DATA and platform in SCORECARD_DATA.get(brand, {})
    has_targets = key in JBP_TARGETS

    if st.button("Generate JBP Pack", type="primary"):
        if not has_data:
            st.warning(f"No demo data for {brand} on {platform}. Try Al Ain Water + Amazon.ae or Al Foah + Amazon.ae.")
        else:
            metrics = SCORECARD_DATA[brand][platform]
            targets = JBP_TARGETS.get(key, {})
            actions = PAST_QBR_ACTIONS.get(key, [])

            st.markdown("---")

            # ── Section 1: KPI Summary ──
            st.subheader(f"KPI Summary — {brand} x {platform} | {period}")
            kpi_cols = st.columns(4)
            with kpi_cols[0]:
                gmv = metrics["gmv_aed"]
                target_gmv = targets.get("gmv_target", gmv)
                delta_pct = round((gmv - target_gmv) / target_gmv * 100, 1)
                st.metric("GMV (AED)", f"{gmv:,.0f}", f"{delta_pct:+.1f}% vs target")
            with kpi_cols[1]:
                st.metric("Units Sold", f"{metrics['units']:,}")
            with kpi_cols[2]:
                st.metric("Conversion Rate", f"{metrics['conversion']}%")
            with kpi_cols[3]:
                if metrics["ad_roas"] > 0:
                    st.metric("Ad ROAS", f"{metrics['ad_roas']}x")
                else:
                    st.metric("Ad ROAS", "N/A")

            kpi_cols2 = st.columns(4)
            with kpi_cols2[0]:
                st.metric("Return Rate", f"{metrics['return_rate']}%")
            with kpi_cols2[1]:
                color = "normal" if metrics["sla_compliance"] >= 90 else "inverse"
                st.metric("SLA Compliance", f"{metrics['sla_compliance']}%", delta_color=color)
            with kpi_cols2[2]:
                st.metric("Content Score", f"{metrics['content_score']}/100")
            with kpi_cols2[3]:
                ad_spend = targets.get("ad_spend", 0)
                if ad_spend:
                    st.metric("Ad Spend (AED)", f"{ad_spend:,.0f}")

            # ── Section 2: Performance vs Target ──
            if has_targets:
                st.subheader("Performance vs Targets")
                perf_data = {
                    "Metric": ["GMV", "Content Score"],
                    "Actual": [metrics["gmv_aed"], metrics["content_score"]],
                    "Target": [targets["gmv_target"], 80],
                }
                perf_df = pd.DataFrame(perf_data)
                perf_df["Gap"] = perf_df["Actual"] - perf_df["Target"]
                perf_df["Status"] = perf_df["Gap"].apply(lambda x: "On Track" if x >= 0 else "Behind")
                st.dataframe(perf_df, use_container_width=True, hide_index=True)

            # ── Section 3: Past QBR Action Items ──
            if actions:
                st.subheader("Previous QBR Action Items")
                action_df = pd.DataFrame(actions)
                action_df.columns = ["Action Item", "Owner", "Status"]

                def color_status(val):
                    return "background-color: #dcfce7" if val == "done" else "background-color: #fef9c3"
                st.dataframe(action_df.style.map(color_status, subset=["Status"]),
                             use_container_width=True, hide_index=True)

                open_count = sum(1 for a in actions if a["status"] == "open")
                if open_count:
                    st.warning(f"{open_count} action(s) still open — address in QBR agenda.")

            # ── Section 4: Commercial Calendar Alignment ──
            st.subheader("Upcoming Commercial Calendar")
            cal_rows = [e for e in COMMERCIAL_CALENDAR if platform in e["platforms"]]
            if cal_rows:
                cal_df = pd.DataFrame(cal_rows)[["event", "start", "end"]]
                cal_df.columns = ["Event", "Start", "End"]
                st.dataframe(cal_df, use_container_width=True, hide_index=True)
            else:
                st.info(f"No scheduled events for {platform} in demo data.")

            # ── Section 5: Talking Points ──
            st.subheader("Suggested Talking Points")
            points = []
            if metrics["content_score"] < 70:
                points.append(f"Content score is {metrics['content_score']}/100 — request platform support for A+ / enhanced content.")
            if metrics["return_rate"] > 2.0:
                points.append(f"Return rate at {metrics['return_rate']}% — investigate root cause (damaged goods? wrong expectations?).")
            if metrics["sla_compliance"] < 90:
                points.append(f"SLA compliance dropped to {metrics['sla_compliance']}% — escalate fulfillment issues.")
            if metrics.get("ad_roas", 0) > 0 and metrics["ad_roas"] < 3.0:
                points.append(f"Ad ROAS at {metrics['ad_roas']}x — review keyword strategy and bid optimization.")
            if has_targets and metrics["gmv_aed"] < targets["gmv_target"]:
                gap = targets["gmv_target"] - metrics["gmv_aed"]
                points.append(f"GMV gap of AED {gap:,.0f} vs target — discuss incremental growth levers (promo, new SKUs).")
            if not points:
                points.append("Performance is on track. Focus on growth initiatives and next quarter's targets.")

            for i, p in enumerate(points, 1):
                st.markdown(f"**{i}.** {p}")

            # ── Section 6: Negotiation Position ──
            st.subheader("Negotiation Recommendations")
            nego = []
            if metrics["gmv_aed"] > 500000:
                nego.append("**Leverage:** High GMV contribution — push for reduced commission tier or co-funded media credits.")
            if len(SCORECARD_DATA.get(brand, {})) >= 3:
                nego.append("**Multi-platform presence:** Brand is on 3+ platforms — use competitive positioning to negotiate better terms.")
            if has_targets and targets.get("new_skus", 0) >= 3:
                nego.append(f"**New SKU pipeline:** {targets['new_skus']} new SKUs planned — request onboarding support and launch visibility.")
            if metrics.get("ad_roas", 0) >= 4.0:
                nego.append(f"**High ROAS ({metrics['ad_roas']}x):** Strong ad efficiency — propose scaling ad budget with platform co-investment.")
            if not nego:
                nego.append("Standard negotiation position. Focus on SLA improvements and content support.")
            for n in nego:
                st.markdown(f"- {n}")

            # ── Section 7: Agenda Draft ──
            st.subheader("Draft QBR Agenda")
            agenda = f"""
**{brand} x {platform} — Quarterly Business Review**
**Period:** {period}

1. **Performance Review** (15 min)
   - GMV, units, conversion vs targets
   - Ad performance and ROAS
   - Return rate and SLA compliance

2. **Action Item Review** (10 min)
   - Status of {len(actions)} items from last QBR
   - Blockers and escalations

3. **Commercial Calendar** (10 min)
   - Upcoming events: {', '.join(e['event'] for e in cal_rows[:3])}
   - Joint investment and promotional plans

4. **Content & Catalog** (10 min)
   - Content score improvement roadmap
   - New SKU onboarding plan

5. **Growth Initiatives** (10 min)
   - New category/SKU expansion
   - Retail media strategy
   - Platform beta features

6. **Next Steps & Action Items** (5 min)
"""
            st.markdown(agenda)


# ════════════════════════════════════════════════════════════════════════
# PAGE 2 — CROSS-PLATFORM SCORECARD
# ════════════════════════════════════════════════════════════════════════
elif page.startswith("2"):
    st.title("Cross-Platform Scorecard & Gap Analyzer")
    st.markdown("Unified view across all brands and platforms — identify gaps, compare BUs, surface priorities.")

    # ── Build master dataframe ──
    rows = []
    for brand, platforms in SCORECARD_DATA.items():
        bu = next((b["bu"] for b in BRANDS if b["name"] == brand), "Unknown")
        for plat, m in platforms.items():
            rows.append({"Brand": brand, "BU": bu, "Platform": plat, **m})
    df = pd.DataFrame(rows)

    # ── Filters ──
    filter_cols = st.columns(3)
    with filter_cols[0]:
        sel_brands = st.multiselect("Filter brands", BRAND_NAMES, default=BRAND_NAMES)
    with filter_cols[1]:
        sel_platforms = st.multiselect("Filter platforms", PLATFORMS, default=PLATFORMS)
    with filter_cols[2]:
        metric = st.selectbox("Heatmap metric", ["gmv_aed", "conversion", "ad_roas", "return_rate", "sla_compliance", "content_score"])

    filtered = df[df["Brand"].isin(sel_brands) & df["Platform"].isin(sel_platforms)]

    if filtered.empty:
        st.info("No data for selected filters. Adjust brand/platform selection.")
    else:
        # ── Heatmap ──
        st.subheader(f"Heatmap: {metric}")
        pivot = filtered.pivot_table(index="Brand", columns="Platform", values=metric, aggfunc="first")

        # Choose color scale based on metric
        if metric in ["return_rate"]:
            colorscale = "RdYlGn_r"  # lower is better
        else:
            colorscale = "RdYlGn"  # higher is better

        fig = go.Figure(data=go.Heatmap(
            z=pivot.values,
            x=pivot.columns.tolist(),
            y=pivot.index.tolist(),
            colorscale=colorscale,
            text=pivot.values,
            texttemplate="%{text:.1f}" if metric != "gmv_aed" else "%{text:,.0f}",
            textfont={"size": 14},
            hoverongaps=False,
        ))
        fig.update_layout(height=350, margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig, use_container_width=True)

        # ── Summary table ──
        st.subheader("Full Scorecard")
        display_df = filtered.copy()
        display_df["gmv_aed"] = display_df["gmv_aed"].apply(lambda x: f"{x:,.0f}")
        display_df.columns = ["Brand", "BU", "Platform", "GMV (AED)", "Units", "Conv %",
                              "Ad ROAS", "Return %", "SLA %", "Content Score"]
        st.dataframe(display_df, use_container_width=True, hide_index=True)

        # ── Top 3 Gaps ──
        st.subheader("Top Gaps & Recommendations")
        gaps = []
        for _, row in filtered.iterrows():
            if row["content_score"] < 60:
                gaps.append({"Brand": row["Brand"], "Platform": row["Platform"],
                             "Issue": f"Content score {row['content_score']}/100",
                             "Priority": "HIGH",
                             "Recommendation": "Urgent content refresh — titles, images, A+ content"})
            if row["sla_compliance"] < 90:
                gaps.append({"Brand": row["Brand"], "Platform": row["Platform"],
                             "Issue": f"SLA compliance {row['sla_compliance']}%",
                             "Priority": "HIGH",
                             "Recommendation": "Escalate fulfillment SLA with platform ops team"})
            if row["return_rate"] > 2.5:
                gaps.append({"Brand": row["Brand"], "Platform": row["Platform"],
                             "Issue": f"Return rate {row['return_rate']}%",
                             "Priority": "MEDIUM",
                             "Recommendation": "Root cause analysis — packaging, listing accuracy, or logistics"})
            if row["conversion"] < 5.0:
                gaps.append({"Brand": row["Brand"], "Platform": row["Platform"],
                             "Issue": f"Conversion {row['conversion']}%",
                             "Priority": "MEDIUM",
                             "Recommendation": "Review pricing, content, and search ranking"})

        if gaps:
            gap_df = pd.DataFrame(gaps)

            def color_priority(val):
                if val == "HIGH":
                    return "background-color: #fecaca; color: #991b1b"
                return "background-color: #fef9c3; color: #854d0e"

            st.dataframe(gap_df.style.map(color_priority, subset=["Priority"]),
                         use_container_width=True, hide_index=True)
        else:
            st.success("No critical gaps detected across selected brands and platforms.")

        # ── BU Comparison ──
        st.subheader("BU-Level Comparison")
        bu_agg = filtered.groupby("BU").agg(
            total_gmv=("gmv_aed", "sum"),
            avg_conversion=("conversion", "mean"),
            avg_content=("content_score", "mean"),
            avg_sla=("sla_compliance", "mean"),
            platform_count=("Platform", "nunique"),
        ).round(1)
        bu_agg["total_gmv"] = bu_agg["total_gmv"].apply(lambda x: f"AED {x:,.0f}")
        bu_agg.columns = ["Total GMV", "Avg Conv %", "Avg Content", "Avg SLA %", "Platforms"]
        st.dataframe(bu_agg, use_container_width=True)


# ════════════════════════════════════════════════════════════════════════
# PAGE 3 — PLATFORM & PILOT EVALUATOR
# ════════════════════════════════════════════════════════════════════════
elif page.startswith("3"):
    st.title("Platform & Pilot Evaluator")
    st.markdown("Structured go / no-go / pilot assessment for new platforms, channels, and features.")

    # ── Select platform to evaluate ──
    platform_choice = st.selectbox("Select platform / initiative to evaluate", list(PLATFORM_PROFILES.keys()))
    profile = PLATFORM_PROFILES[platform_choice]

    # ── Platform profile ──
    st.subheader("Platform Profile")
    prof_cols = st.columns(3)
    with prof_cols[0]:
        st.markdown(f"**Type:** {profile['type']}")
        st.markdown(f"**Commission:** {profile['commission']}")
    with prof_cols[1]:
        st.markdown(f"**Min Assortment:** {profile['min_assortment']}")
        st.markdown(f"**Fulfillment:** {profile['fulfillment']}")
    with prof_cols[2]:
        st.markdown(f"**Audience:** {profile['audience']}")
        st.markdown(f"**Data Access:** {profile['data_access']}")
    st.info(f"**Notes:** {profile['notes']}")

    # ── Scoring ──
    st.subheader("Evaluation Scorecard")
    st.markdown("Rate each criterion 1-10. Weights are pre-set based on group strategy priorities.")

    scores = {}
    # Set smart defaults based on platform
    defaults = {
        "Kibsons (E-grocery)":       [7, 5, 6, 7, 4, 4, 6, 5],
        "Noon Retail Media":         [9, 7, 8, 3, 2, 8, 9, 8],
        "Amazon Fresh UAE":          [8, 6, 8, 6, 5, 9, 8, 7],
        "YallaMarket":               [5, 4, 4, 7, 6, 3, 5, 6],
        "Deliveroo (Grocery)":       [5, 4, 5, 6, 5, 3, 5, 5],
    }
    default_scores = defaults.get(platform_choice, [5] * 8)

    for i, c in enumerate(EVAL_CRITERIA):
        col_name, col_slider = st.columns([2, 3])
        with col_name:
            st.markdown(f"**{c['criterion']}** (weight: {c['weight']}%)")
            st.caption(c["description"])
        with col_slider:
            scores[c["criterion"]] = st.slider(
                c["criterion"], 1, 10, default_scores[i],
                key=f"eval_{i}", label_visibility="collapsed"
            )

    if st.button("Run Evaluation", type="primary"):
        st.markdown("---")

        # Calculate weighted score
        total_weighted = 0
        max_possible = 0
        detail_rows = []
        for c in EVAL_CRITERIA:
            raw = scores[c["criterion"]]
            weighted = raw * c["weight"] / 10
            total_weighted += weighted
            max_possible += c["weight"]
            detail_rows.append({
                "Criterion": c["criterion"],
                "Score (1-10)": raw,
                "Weight": f"{c['weight']}%",
                "Weighted": round(weighted, 1),
            })

        overall = round(total_weighted, 1)

        # Decision logic
        if overall >= 75:
            decision = "GO"
            decision_color = "#16a34a"
            decision_text = "Strong strategic and commercial fit. Recommend full launch."
        elif overall >= 55:
            decision = "PILOT"
            decision_color = "#ca8a04"
            decision_text = "Promising but needs validation. Recommend structured pilot."
        else:
            decision = "NO-GO"
            decision_color = "#dc2626"
            decision_text = "Insufficient fit or high risk. Revisit when conditions change."

        # Display decision
        st.markdown(f"""
        <div style="text-align:center; padding:20px; border-radius:12px; background-color:{decision_color}15; border: 2px solid {decision_color}">
            <h1 style="color:{decision_color}; margin:0">{decision}</h1>
            <p style="font-size:1.2em; margin:5px 0">{overall} / 100</p>
            <p>{decision_text}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("")

        # Detail table
        st.subheader("Score Breakdown")
        detail_df = pd.DataFrame(detail_rows)

        def color_score(val):
            if isinstance(val, (int, float)):
                if val >= 7: return "background-color: #dcfce7"
                if val >= 4: return "background-color: #fef9c3"
                return "background-color: #fecaca"
            return ""

        st.dataframe(detail_df.style.map(color_score, subset=["Score (1-10)"]),
                     use_container_width=True, hide_index=True)

        # Radar chart
        st.subheader("Evaluation Radar")
        criteria_names = [c["criterion"] for c in EVAL_CRITERIA]
        score_vals = [scores[c] for c in criteria_names]
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=score_vals + [score_vals[0]],
            theta=criteria_names + [criteria_names[0]],
            fill="toself",
            name=platform_choice,
            fillcolor="rgba(59, 130, 246, 0.2)",
            line_color="#3b82f6",
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
            height=400, margin=dict(l=80, r=80, t=30, b=30),
        )
        st.plotly_chart(fig, use_container_width=True)

        # Pilot plan (if PILOT decision)
        if decision == "PILOT":
            st.subheader("Recommended Pilot Plan")
            st.markdown(f"""
| Parameter | Recommendation |
|-----------|---------------|
| **Scope** | 2-3 brands, top-selling SKUs per category |
| **Duration** | 8-12 weeks |
| **KPIs** | GMV, conversion rate, incremental vs cannibalized revenue, ROAS |
| **Kill criteria** | <2% conversion after 6 weeks, >3% return rate, negative margin |
| **Owner** | E-commerce Hub (coordination) + Brand Teams (content/catalog) |
| **Investment** | AED 15-25K (listing setup, initial ad spend, content creation) |
| **Review** | Bi-weekly check-ins, full review at week 8 |
""")

        # Comparison vs existing platforms
        st.subheader("Context: Current Platform Portfolio")
        existing = []
        for brand, plats in SCORECARD_DATA.items():
            for plat, m in plats.items():
                existing.append({"Platform": plat, "Brand": brand, "GMV": m["gmv_aed"], "Conv %": m["conversion"]})
        ex_df = pd.DataFrame(existing)
        ex_agg = ex_df.groupby("Platform").agg(
            brands=("Brand", "nunique"),
            total_gmv=("GMV", "sum"),
            avg_conv=("Conv %", "mean"),
        ).round(1).sort_values("total_gmv", ascending=False)
        ex_agg["total_gmv"] = ex_agg["total_gmv"].apply(lambda x: f"AED {x:,.0f}")
        ex_agg.columns = ["Brands Active", "Total GMV", "Avg Conv %"]
        st.dataframe(ex_agg, use_container_width=True)


# ════════════════════════════════════════════════════════════════════════
# PAGE 4 — LISTING QUALITY CHECKER
# ════════════════════════════════════════════════════════════════════════
elif page.startswith("4"):
    st.title("Listing Quality Checker")
    st.caption("Audit marketplace listings against content & compliance standards  •  Demo — Agthia portfolio SKUs")

    # ── helpers ──
    def weak_listing(p):
        return {
            "title": p["name"],
            "bullets": f"- {p['category']} product\n- By {p['brand']}",
            "description": f"{p['name']} from {p['brand']}.",
            "image_count": 2,
        }

    def rule_audit(product, listing):
        issues, dims = [], {}
        title = listing["title"].strip()
        t_score = 100
        if len(title) < 60:
            t_score -= 30
            issues.append({"severity": "high", "field": "title", "fix": "Expand title to 80-150 chars with brand, size, key benefit."})
        if product["brand"].lower() not in title.lower():
            t_score -= 25
            issues.append({"severity": "high", "field": "title", "fix": f"Include brand name '{product['brand']}' in the title."})
        if len(title) > 200:
            t_score -= 15
            issues.append({"severity": "med", "field": "title", "fix": "Title too long (>200 chars). Keep under 200."})
        dims["title"] = max(t_score, 0)

        bullet_lines = [b.strip() for b in listing["bullets"].strip().splitlines() if b.strip()]
        b_score = min(len(bullet_lines) * 20, 100)
        if len(bullet_lines) < 5:
            issues.append({"severity": "high", "field": "bullets", "fix": f"Add {5 - len(bullet_lines)} more bullet points (target >= 5)."})
        dims["bullets"] = b_score

        desc = listing["description"].strip()
        d_score = min(len(desc) // 2, 100)
        if len(desc) < 150:
            issues.append({"severity": "high", "field": "description", "fix": "Expand description to 150-1000 chars with features, usage, and benefits."})
        dims["description"] = min(d_score, 100)

        img = listing["image_count"]
        i_score = min(img * 20, 100)
        if img < 5:
            issues.append({"severity": "med", "field": "imagery", "fix": f"Add {5 - img} more images (target >= 5 including lifestyle shots)."})
        dims["imagery"] = i_score

        seo_score = 50
        keywords = [product["brand"].lower(), product["category"].lower()]
        combined = (title + " " + listing["bullets"] + " " + desc).lower()
        for kw in keywords:
            if kw in combined:
                seo_score += 25
        dims["seo"] = min(seo_score, 100)

        c_score = 80
        for term in ["cure", "treat", "heal", "prevent disease"]:
            if term in combined:
                c_score -= 30
                issues.append({"severity": "high", "field": "compliance", "fix": f"Remove medical claim: '{term}'."})
        dims["compliance"] = max(c_score, 0)

        overall = round(sum(dims.values()) / len(dims))
        suggested_title = f"{product['brand']} {product['name']} — Premium {product['category']} | UAE"
        suggested_bullets = [
            f"- Brand: {product['brand']}", f"- Category: {product['category']}",
            f"- RRP: AED {product['rrp_aed']:.2f}", "- Suitable for the whole family",
            "- Available across UAE retailers",
        ]
        return {"overall_score": overall, "dimensions": dims, "issues": issues,
                "rewritten_title": suggested_title, "rewritten_bullets": suggested_bullets}

    def llm_audit(product, listing):
        client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
        user_prompt = json.dumps({
            "brand": product["brand"], "sku": product["sku_id"],
            "category": product["category"], "rrp_aed": product["rrp_aed"],
            "title": listing["title"], "bullets": listing["bullets"],
            "description": listing["description"], "image_count": listing["image_count"],
        })
        msg = client.messages.create(
            model="claude-sonnet-4-20250514", max_tokens=1024,
            system=textwrap.dedent("""\
                You are a UAE FMCG marketplace listing manager. Audit the product listing
                for Amazon.ae / Noon. Check food compliance basics (allergens if applicable,
                no medical claims). Respond with JSON only matching this schema:
                {"overall_score": int 0-100,
                 "dimensions": {"title": int, "bullets": int, "description": int,
                                "imagery": int, "seo": int, "compliance": int},
                 "issues": [{"severity":"high|med|low","field":"...","fix":"..."}],
                 "rewritten_title": "...",
                 "rewritten_bullets": ["...", "..."]}"""),
            messages=[{"role": "user", "content": user_prompt}],
        )
        return json.loads(msg.content[0].text)

    # ── UI ──
    selected = st.selectbox("Choose a SKU", list(SKU_MAP.keys()))
    product = SKU_MAP[selected]
    defaults = weak_listing(product)

    col1, col2 = st.columns(2)
    with col1:
        title_input = st.text_input("Product title", value=defaults["title"])
        bullets_input = st.text_area("Bullet points (one per line)", value=defaults["bullets"], height=140)
    with col2:
        desc_input = st.text_area("Description", value=defaults["description"], height=100)
        img_count = st.slider("Number of images", 1, 10, defaults["image_count"])

    listing = {"title": title_input, "bullets": bullets_input, "description": desc_input, "image_count": img_count}

    if st.button("Run audit", type="primary"):
        with st.spinner("Auditing listing..."):
            if HAS_LLM:
                try:
                    result = llm_audit(product, listing)
                except Exception as e:
                    st.warning(f"LLM call failed ({e}); falling back to rules.")
                    result = rule_audit(product, listing)
            else:
                result = rule_audit(product, listing)

        st.metric("Overall Listing Score", f"{result['overall_score']} / 100")

        dims = result["dimensions"]
        df = pd.DataFrame({"Dimension": list(dims.keys()), "Score": list(dims.values())})
        fig = px.bar(df, x="Score", y="Dimension", orientation="h", range_x=[0, 100],
                     color="Score", color_continuous_scale=["#ef4444", "#f59e0b", "#22c55e"])
        fig.update_layout(height=280, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True)

        issues = result.get("issues", [])
        with st.expander(f"Issues found ({len(issues)})", expanded=bool(issues)):
            if not issues:
                st.success("No issues detected.")
            for iss in issues:
                icon = {"high": "!", "med": "~", "low": "i"}.get(iss["severity"], "")
                st.markdown(f"**[{iss['severity'].upper()}] {iss['field']}** — {iss['fix']}")

        st.subheader("Suggested improvements")
        if HAS_LLM:
            st.info("Suggestions powered by Claude")
        else:
            st.info("Rule-based suggestions (add ANTHROPIC_API_KEY for AI rewrites)")
        st.text_input("Rewritten title", value=result.get("rewritten_title", ""), disabled=True)
        for b in result.get("rewritten_bullets", []):
            st.text(b)

import os

def generate_dashboard(kpis, output_path="reports/index.html"):
    """
    Generates a stunning static HTML dashboard embedding the KPIs and charts.
    """
    total_rev = kpis.get('total_revenue', 0)
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Retail Analytics Pipeline Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #0f172a;
            --text-color: #f8fafc;
            --card-bg: rgba(30, 41, 59, 0.7);
            --accent: #38bdf8;
        }}
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Inter', sans-serif;
            background: var(--bg-color);
            color: var(--text-color);
            background-image: 
                radial-gradient(at 0% 0%, hsla(253,16%,7%,1) 0, transparent 50%), 
                radial-gradient(at 50% 0%, hsla(225,39%,30%,1) 0, transparent 50%), 
                radial-gradient(at 100% 0%, hsla(339,49%,30%,1) 0, transparent 50%);
            min-height: 100vh;
        }}
        header {{
            padding: 3rem 2rem;
            text-align: center;
        }}
        h1 {{
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
            background: -webkit-linear-gradient(45deg, #38bdf8, #818cf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        p.subtitle {{
            color: #94a3b8;
            font-size: 1.1rem;
        }}
        .kpi-container {{
            display: flex;
            justify-content: center;
            margin-bottom: 2rem;
        }}
        .kpi-card {{
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
            width: 300px;
        }}
        .kpi-card h3 {{
            margin: 0 0 0.5rem 0;
            font-weight: 400;
            color: #cbd5e1;
        }}
        .kpi-card .value {{
            font-size: 2.5rem;
            font-weight: 700;
            color: var(--accent);
        }}
        .charts-container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 2rem 4rem 2rem;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
        }}
        .chart-card {{
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease;
        }}
        .chart-card:hover {{
            transform: translateY(-5px);
        }}
        .chart-card h2 {{
            font-size: 1.2rem;
            margin-top: 0;
            margin-bottom: 1rem;
            color: #e2e8f0;
        }}
        .chart-card img {{
            width: 100%;
            height: auto;
            border-radius: 8px;
        }}
        @media (max-width: 768px) {{
            .charts-container {{
                grid-template-columns: 1fr;
            }}
        }}
        footer {{
            text-align: center;
            padding: 2rem;
            color: #64748b;
            font-size: 0.9rem;
        }}
    </style>
</head>
<body>

    <header>
        <h1>Retail Sales Analytics</h1>
        <p class="subtitle">Automated Data Pipeline Reports (Gold Layer)</p>
    </header>

    <div class="kpi-container">
        <div class="kpi-card">
            <h3>Total Processed Revenue</h3>
            <div class="value">${total_rev:,.2f}</div>
        </div>
    </div>

    <div class="charts-container">
        <div class="chart-card">
            <h2>Monthly Revenue Trends</h2>
            <img src="./monthly_revenue.png" alt="Monthly Revenue Chart">
        </div>
        <div class="chart-card">
            <h2>Category Performance</h2>
            <img src="./category_sales.png" alt="Category Sales Chart">
        </div>
    </div>

    <footer>
        <p>Generated automatically by GitHub Actions CI/CD Pipeline</p>
    </footer>

</body>
</html>"""
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print(f"Dashboard successfully generated at {output_path}")

if __name__ == "__main__":
    generate_dashboard({'total_revenue': 1250000.00})

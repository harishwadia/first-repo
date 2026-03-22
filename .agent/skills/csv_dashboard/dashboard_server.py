import argparse
import os
import socket
import pandas as pd
from flask import Flask, render_template, jsonify, request

app = Flask(__name__,
            template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

CSV_PATH = None
df = None

def load_csv(path):
    global df
    df = pd.read_csv(path)
    # Clean column names
    df.columns = [c.strip() for c in df.columns]
    return df

def get_local_ip():
    """Get the local IP address for WiFi sharing."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/columns')
def api_columns():
    """Return column names and their inferred types."""
    cols = []
    for c in df.columns:
        if pd.api.types.is_numeric_dtype(df[c]):
            dtype = 'numeric'
        elif pd.api.types.is_datetime64_any_dtype(df[c]):
            dtype = 'date'
        else:
            # Try to parse as date
            try:
                pd.to_datetime(df[c])
                dtype = 'date'
            except Exception:
                dtype = 'categorical'
        cols.append({'name': c, 'type': dtype})
    return jsonify(cols)

@app.route('/api/stats')
def api_stats():
    """Return summary KPI stats for numeric columns."""
    stats = []
    stats.append({'label': 'Total Records', 'value': int(len(df)), 'icon': '📋'})
    for c in df.columns:
        if pd.api.types.is_numeric_dtype(df[c]):
            stats.append({'label': f'Total {c}', 'value': f'{df[c].sum():,.0f}', 'icon': '💰'})
            stats.append({'label': f'Avg {c}', 'value': f'{df[c].mean():,.0f}', 'icon': '📊'})
    return jsonify(stats)

@app.route('/api/chart-data')
def api_chart_data():
    """Auto-generate chart datasets based on column types."""
    charts = []

    # Bar chart for each categorical column (top 10 values)
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]):
            try:
                pd.to_datetime(df[c])
                continue  # skip dates
            except Exception:
                pass
            counts = df[c].value_counts().head(10)
            charts.append({
                'type': 'bar',
                'title': f'{c} Distribution',
                'labels': counts.index.tolist(),
                'values': counts.values.tolist()
            })

    # If there's a numeric column and a categorical column, show grouped bar
    numeric_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    cat_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]

    if numeric_cols and cat_cols:
        # Pick first categorical and first numeric for a summary chart
        cat = cat_cols[0]
        num = numeric_cols[0]
        grouped = df.groupby(cat)[num].sum().sort_values(ascending=False).head(10)
        charts.append({
            'type': 'bar',
            'title': f'{num} by {cat}',
            'labels': grouped.index.tolist(),
            'values': grouped.values.tolist()
        })

    # Pie chart for first categorical column
    if cat_cols:
        for c in cat_cols:
            unique = df[c].nunique()
            if 2 <= unique <= 10:
                counts = df[c].value_counts()
                charts.append({
                    'type': 'pie',
                    'title': f'{c} Breakdown',
                    'labels': counts.index.tolist(),
                    'values': counts.values.tolist()
                })
                break

    return jsonify(charts)

@app.route('/api/data')
def api_data():
    """Return paginated, searchable, sortable table data."""
    search = request.args.get('search', '').lower()
    sort_col = request.args.get('sort', '')
    sort_dir = request.args.get('dir', 'asc')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 15))

    filtered = df.copy()

    # Search across all columns
    if search:
        mask = filtered.apply(lambda row: row.astype(str).str.lower().str.contains(search).any(), axis=1)
        filtered = filtered[mask]

    # Sort
    if sort_col and sort_col in filtered.columns:
        ascending = sort_dir == 'asc'
        filtered = filtered.sort_values(by=sort_col, ascending=ascending)

    total = len(filtered)
    start = (page - 1) * per_page
    end = start + per_page
    page_data = filtered.iloc[start:end]

    return jsonify({
        'columns': list(df.columns),
        'rows': page_data.values.tolist(),
        'total': total,
        'page': page,
        'per_page': per_page,
        'total_pages': max(1, (total + per_page - 1) // per_page)
    })

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CSV Dashboard Server')
    parser.add_argument('--csv', required=True, help='Path to the CSV file')
    parser.add_argument('--port', type=int, default=5050, help='Server port (default: 5050)')
    args = parser.parse_args()

    CSV_PATH = args.csv
    load_csv(CSV_PATH)

    local_ip = get_local_ip()
    port = args.port

    print("\n" + "=" * 60)
    print("  📊  CSV DASHBOARD / CRM  — LIVE")
    print("=" * 60)
    print(f"  📁 CSV File   : {CSV_PATH}")
    print(f"  📋 Records    : {len(df)}")
    print(f"  📌 Columns    : {', '.join(df.columns)}")
    print("-" * 60)
    print(f"  🖥  Local      : http://localhost:{port}")
    print(f"  📱 WiFi Share : http://{local_ip}:{port}")
    print("=" * 60)
    print("  Share the WiFi URL with any device on your network!")
    print("  Press Ctrl+C to stop.\n")

    app.run(host='0.0.0.0', port=port, debug=False)

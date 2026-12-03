import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 8000))

SERVICES = [
    {
        "tag": "Website",
        "title": "Startup Website",
        "desc": "Modern responsive website for your brand.",
        "price": "₹2,999",
    },
    {
        "tag": "Presentation",
        "title": "Pitch / Business Presentation",
        "desc": "Clean slide deck for clients and investors.",
        "price": "₹999",
    },
    {
        "tag": "Design",
        "title": "Social Media & Poster Pack",
        "desc": "Eye-catching promotional posts and posters.",
        "price": "₹799",
    },
    {
        "tag": "Branding",
        "title": "Visiting Card Design",
        "desc": "Print-ready business card design.",
        "price": "₹499",
    },
    {
        "tag": "Service",
        "title": "Logo Design",
        "desc": "Professional, custom logo design tailored to your brand identity.",
        "price": "₹299",
    },
]

ORDERS = []


def render_page(message=""):
    cards_html = ""
    options_html = ""
    for svc in SERVICES:
        label = f"{svc['title']} ({svc['price']})"
        cards_html += f"""
        <div class="card">
            <span class="tag">{svc['tag']}</span>
            <h3>{svc['title']}</h3>
            <p>{svc['desc']}</p>
            <div class="price">{svc['price']}</div>
        </div>
        """
        options_html += f'<option value="{label}">{label}</option>'

    orders_rows = ""
    if ORDERS:
        for idx, o in enumerate(ORDERS, start=1):
            orders_rows += f"""
            <tr>
                <td>{idx}</td>
                <td>{o['name']}</td>
                <td>{o['phone']}</td>
                <td>{o['service']}</td>
                <td>{o['details']}</td>
            </tr>
            """
    else:
        orders_rows = '<tr><td colspan="5" style="text-align:center;">No orders yet.</td></tr>'

    notice_html = f'<div class="notice">{message}</div>' if message else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Grow — Brand & Digital Services</title>
    <style>
        * {{ box-sizing: border-box; font-family: Arial, sans-serif; }}
        body {{ margin: 0; background: #f5f7fb; color: #1f2937; }}
        header {{ background: #111827; color: #fff; padding: 28px 20px; text-align: center; }}
        header h1 {{ margin: 0 0 8px; font-size: 2rem; }}
        header p {{ margin: 0; color: #d1d5db; }}
        .container {{ max-width: 960px; margin: 28px auto; padding: 0 16px; }}
        .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; margin-bottom: 32px; }}
        .card {{ background: #fff; border-radius: 10px; padding: 18px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
        .tag {{ display: inline-block; background: #e0e7ff; color: #3730a3; padding: 3px 9px; border-radius: 999px; font-size: 12px; font-weight: bold; }}
        .price {{ margin-top: 12px; font-size: 18px; font-weight: bold; color: #059669; }}
        .box {{ background: #fff; border-radius: 10px; padding: 22px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); margin-bottom: 28px; }}
        label {{ display: block; margin-top: 12px; font-weight: bold; font-size: 14px; }}
        input, select, textarea {{ width: 100%; padding: 10px; margin-top: 6px; border: 1px solid #d1d5db; border-radius: 6px; font-size: 14px; }}
        button {{ margin-top: 16px; background: #2563eb; color: #fff; border: none; padding: 12px 20px; border-radius: 6px; font-size: 15px; cursor: pointer; }}
        button:hover {{ background: #1d4ed8; }}
        .notice {{ background: #dcfce7; color: #166534; padding: 12px 16px; border-radius: 6px; margin-bottom: 18px; font-weight: bold; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
        th, td {{ border: 1px solid #e5e7eb; padding: 10px; text-align: left; font-size: 14px; }}
        th {{ background: #f9fafb; }}
        footer {{ text-align: center; padding: 20px; color: #6b7280; font-size: 13px; }}
    </style>
</head>
<body>
    <header>
        <h1>Grow</h1>
        <p>Websites, Presentations, Posters, Social Posts & Visiting Cards</p>
    </header>
    <div class="container">
        {notice_html}
        <h2>Available Services & Products</h2>
        <div class="grid">
            {cards_html}
        </div>

        <div class="box">
            <h2>Place an Order</h2>
            <form method="POST" action="/order">
                <label>Your Name *</label>
                <input type="text" name="name" placeholder="Enter your name" required />

                <label>Phone / WhatsApp *</label>
                <input type="text" name="phone" placeholder="Enter contact number" required />

                <label>Select Service / Item *</label>
                <select name="service" required>
                    {options_html}
                </select>

                <label>Project Details</label>
                <textarea name="details" rows="3" placeholder="Share business name, colors, deadline, or extra details..."></textarea>

                <button type="submit">Submit Order</button>
            </form>
        </div>

        <div class="box">
            <h2>Owner Orders ({len(ORDERS)})</h2>
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Name</th>
                        <th>Phone</th>
                        <th>Service</th>
                        <th>Details</th>
                    </tr>
                </thead>
                <tbody>
                    {orders_rows}
                </tbody>
            </table>
        </div>
    </div>
    <footer>© 2026 Grow. All rights reserved.</footer>
</body>
</html>"""


class GrowHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode("utf-8"))
            return

        body = render_page().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(length).decode("utf-8")
        form = parse_qs(raw_data)

        order = {
            "name": form.get("name", [""])[0].strip(),
            "phone": form.get("phone", [""])[0].strip(),
            "service": form.get("service", [""])[0].strip(),
            "details": form.get("details", [""])[0].strip(),
        }
        if order["name"] and order["phone"]:
            ORDERS.append(order)
            msg = f"Order received from {order['name']} for {order['service']}!"
        else:
            msg = "Please fill in your name and contact number."

        body = render_page(msg).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), GrowHandler)
    print(f"Grow server running on http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()
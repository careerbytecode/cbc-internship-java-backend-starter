"""Practice shop of the Java Backend with Spring Boot + AI internship (CareerByteCode). You write Java; this small Python helper
(plain Python 3, nothing to install) writes your set's data file and compiles and runs your Java with the JDK, then checks
the output. You need a JDK 17 or newer: GitHub Codespaces has one ready; on a laptop install Temurin JDK 21 (free); in Colab
run  !apt-get -qq install -y openjdk-17-jdk-headless  once. Every set (1-20) is its own shop with its own orders."""
import csv, os, random, shutil, subprocess, sys

SHOPS = ["Anna Bakery", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Fresh Mart", "Spark Electricals",
         "Glow Salon", "Fit Zone", "Paws Pet Store", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care",
         "Pizza Corner", "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
PRODUCTS = ["cake", "bread", "cookie", "juice", "coffee", "sandwich", "muffin", "tea"]
STATUSES = ["NEW", "PAID", "SHIPPED", "DELIVERED", "CANCELLED"]
NAMES = ["Asha", "Ravi", "Meena", "Arun", "Divya", "Karthik", "Priya", "Vikram", "Lakshmi", "Suresh"]


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "kind": "shop that needs an orders API"}


def prices(s):
    r = random.Random(6600 + int(s)); return {p: r.randint(2, 40) * 10 for p in PRODUCTS}


def orders(s):
    """30 orders: dicts with id, customer, product, qty, price (whole rupees each), status."""
    r = random.Random(6700 + int(s)); P = prices(s); out = []
    for k in range(1, 31):
        p = r.choice(PRODUCTS)
        out.append({"id": 100 + k, "customer": r.choice(NAMES), "product": p, "qty": r.randint(1, 6), "price": P[p], "status": r.choice(STATUSES)})
    return out


def bad_lines(s):
    """5 lines a person typed wrong, to test your validation."""
    return ["131,Asha,cake,two,120,NEW", "132,Ravi,,1,50,PAID", "133,Meena,tea,-2,30,NEW", "134,Arun,juice,1,40,LOST", "135,Divya,bread,1"]


def write_data(s, path="data/orders.csv"):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "customer", "product", "qty", "price", "status"])
        for o in orders(s):
            w.writerow([o[k] for k in ("id", "customer", "product", "qty", "price", "status")])
    return path


def total(o):
    return 0 if o["status"] == "CANCELLED" else o["qty"] * o["price"]


def java(sources, main, args=(), timeout=120):
    """Compile the .java files into build/ and run the main class. Returns its output lines. Stops with the compiler's
    message when the code does not compile, so you see exactly which line to fix."""
    if not shutil.which("javac"):
        sys.exit("No JDK found: install JDK 17+ (see the top of orders_data.py), then run again.")
    os.makedirs("build", exist_ok=True)
    env = dict(os.environ); env.pop("JAVA_TOOL_OPTIONS", None); env.pop("_JAVA_OPTIONS", None)
    c = subprocess.run(["javac", "-encoding", "UTF-8", "-d", "build"] + list(sources), capture_output=True, text=True, env=env)
    if c.returncode != 0:
        print(c.stderr.strip()); sys.exit("Fix the Java compile error above, then run again.")
    p = subprocess.run(["java", "-cp", "build", main] + [str(a) for a in args], capture_output=True, text=True, timeout=timeout, env=env)
    if p.returncode != 0:
        print(p.stdout.strip()); print("\n".join(l for l in p.stderr.splitlines() if not l.startswith("Picked up")))
        sys.exit(f"Java stopped with an error (exit {p.returncode}).")
    return p.stdout.splitlines()



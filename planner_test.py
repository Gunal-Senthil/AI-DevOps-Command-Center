from agents.planner import Planner
from agents.router import Router
from agents.analyzer import Analyzer
from parser import parse_response

planner = Planner()
router = Router()
analyzer = Analyzer()

question = input("You: ")

# -----------------------------
# Step 1: Planner
# -----------------------------
plan = planner.plan(question)

print("\n========== PLAN ==========\n")
print(plan)

# -----------------------------
# Step 2: Parser
# -----------------------------
parsed = parse_response(plan)

print("\n========== PARSED ==========\n")
print(parsed)

# -----------------------------
# Step 3: Execute Command
# -----------------------------
print("\n========== EXECUTING ==========\n")

result = router.execute(parsed)

print("\n========== RAW OUTPUT ==========\n")
print(result)

# -----------------------------
# Step 4: AI Analysis
# -----------------------------
print("\n========== AI ANALYSIS ==========\n")

analysis = analyzer.analyze(question, result)

print(analysis)
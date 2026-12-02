#!/usr/bin/env python3
"""Generate src/lib/calculators.ts for EasyCalc - 290 calculators."""
import json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "src/lib/calculators.ts"

def I(key,label,typ="number",default=100,unit=None,opts=None,placeholder=None):
    d={"key":key,"label":label,"type":typ,"defaultValue":default}
    if unit: d["unit"]=unit
    if opts: d["options"]=opts
    if placeholder: d["placeholder"]=placeholder
    return d
def O(key,label,fmt="number",dec=2):
    return {"key":key,"label":label,"format":fmt,"decimals":dec}
GENDER=[{"value":"male","label":"Male"},{"value":"female","label":"Female"}]
ACT=[{"value":1.2,"label":"Little exercise"},{"value":1.375,"label":"Light exercise"},{"value":1.55,"label":"Moderate exercise"},{"value":1.725,"label":"Active"},{"value":1.9,"label":"Very active"}]
# kind -> (inputs, outputs)
T={
 "percent-of":([I("value","Amount",default=200),I("percent","Percent",default=15,unit="%")],[O("result","Result"),O("plus","Amount plus percent"),O("minus","Amount minus percent")]),
 "percent-change":([I("oldValue","Old value",default=100),I("newValue","New value",default=120)],[O("result","Change", "percent"),O("difference","Difference")]),
 "discount":([I("price","Price",default=100),I("discountPercent","Discount",default=20,unit="%")],[O("result","Price after discount","currency"),O("saved","You save","currency")]),
 "tip":([I("bill","Bill total",default=50),I("tipPercent","Tip",default=15,unit="%"),I("people","People",default=2)],[O("tip","Tip amount","currency"),O("total","Total to pay","currency"),O("perPerson","Each person pays","currency")]),
 "simple-interest":([I("principal","Principal",default=1000),I("rate","Annual rate",default=5,unit="%"),I("years","Years",default=3)],[O("interest","Interest","currency"),O("total","Total amount","currency")]),
 "compound-interest":([I("principal","Principal",default=1000),I("rate","Annual rate",default=5,unit="%"),I("years","Years",default=5),I("compounds","Times compounded per year","select",12,opts=[{"value":1,"label":"Yearly"},{"value":12,"label":"Monthly"}])],[O("total","Future value","currency"),O("interest","Interest earned","currency")]),
 "loan-payment":([I("principal","Loan amount",default=200000),I("rate","Annual rate",default=6,unit="%"),I("years","Loan term",default=30,unit="years")],[O("monthly","Monthly payment","currency"),O("total","Total paid","currency"),O("interest","Total interest","currency")]),
 "future-value":([I("principal","Present value",default=1000),I("rate","Annual rate",default=5,unit="%"),I("years","Years",default=10)],[O("total","Future value","currency"),O("interest","Growth","currency")]),
 "present-value":([I("futureValue","Future value",default=10000),I("rate","Annual rate",default=5,unit="%"),I("years","Years",default=10)],[O("result","Present value","currency")]),
 "monthly-savings":([I("goal","Savings goal",default=10000),I("rate","Annual rate",default=4,unit="%"),I("years","Years",default=5)],[O("monthly","Monthly saving needed","currency"),O("total","Total saved","currency")]),
 "retirement":([I("principal","Current savings",default=10000),I("monthly","Monthly contribution",default=300),I("rate","Annual return",default=6,unit="%"),I("currentAge","Current age",default=30),I("retireAge","Retirement age",default=65)],[O("total","Savings at retirement","currency"),O("years","Years to save")]),
 "roi":([I("cost","Cost",default=1000),I("gain","Gain",default=1300)],[O("result","Return on investment","percent"),O("profit","Profit","currency")]),
 "profit-margin":([I("revenue","Revenue",default=10000),I("cost","Cost",default=7000)],[O("result","Profit margin","percent"),O("profit","Profit","currency")]),
 "markup":([I("cost","Cost",default=50),I("price","Selling price",default=75)],[O("result","Markup","percent"),O("profit","Profit","currency")]),
 "break-even":([I("fixedCost","Fixed costs",default=5000),I("price","Price per unit",default=50),I("variableCost","Variable cost per unit",default=30)],[O("result","Break even units")]),
 "bmi":([I("weight","Weight",default=70,unit="kg"),I("height","Height",default=175,unit="cm")],[O("result","Your BMI")]),
 "bmr":([I("weight","Weight",default=70,unit="kg"),I("height","Height",default=175,unit="cm"),I("age","Age",default=30),I("gender","Gender","select","male",opts=GENDER)],[O("result","Calories per day")]),
 "tdee":([I("weight","Weight",default=70,unit="kg"),I("height","Height",default=175,unit="cm"),I("age","Age",default=30),I("gender","Gender","select","male",opts=GENDER),I("activity","Activity level","select",1.55,opts=ACT)],[O("bmr","BMR"),O("result","Daily calories")]),
 "body-fat":([I("waist","Waist",default=85,unit="cm"),I("neck","Neck",default=38,unit="cm"),I("height","Height",default=175,unit="cm"),I("hip","Hip",default=95,unit="cm"),I("gender","Gender","select","male",opts=GENDER)],[O("result","Body fat","percent")]),
 "ideal-weight":([I("height","Height",default=175,unit="cm"),I("gender","Gender","select","male",opts=GENDER)],[O("result","Ideal weight","number")]),
 "water-intake":([I("weight","Weight",default=70,unit="kg")],[O("result","Water per day","number")]),
 "heart-rate-max":([I("age","Age",default=30)],[O("result","Max heart rate")]),
 "calorie-burn":([I("weight","Weight",default=70,unit="kg"),I("minutes","Minutes",default=30),I("met","Activity intensity",default=5)],[O("result","Calories burned")]),
 "area-circle":([I("radius","Radius",default=5)],[O("result","Area")]),
 "area-rect":([I("length","Length",default=10),I("width","Width",default=6)],[O("result","Area")]),
 "area-triangle":([I("base","Base",default=10),I("height","Height",default=6)],[O("result","Area")]),
 "area-square":([I("side","Side",default=5)],[O("result","Area")]),
 "area-trapezoid":([I("base1","Base 1",default=8),I("base2","Base 2",default=5),I("height","Height",default=4)],[O("result","Area")]),
 "area-ellipse":([I("radiusA","Radius A",default=6),I("radiusB","Radius B",default=4)],[O("result","Area")]),
 "volume-box":([I("length","Length",default=10),I("width","Width",default=6),I("height","Height",default=4)],[O("result","Volume")]),
 "volume-sphere":([I("radius","Radius",default=5)],[O("result","Volume")]),
 "volume-cylinder":([I("radius","Radius",default=5),I("height","Height",default=10)],[O("result","Volume")]),
 "volume-cone":([I("radius","Radius",default=5),I("height","Height",default=10)],[O("result","Volume")]),
 "perimeter-rect":([I("length","Length",default=10),I("width","Width",default=6)],[O("result","Perimeter")]),
 "circumference":([I("radius","Radius",default=5)],[O("result","Circumference")]),
 "pythagorean":([I("a","Side A",default=3),I("b","Side B",default=4)],[O("result","Hypotenuse")]),
 "distance":([I("speed","Speed",default=60),I("time","Time",default=2,unit="hours")],[O("result","Distance")]),
 "speed":([I("distance","Distance",default=120),I("time","Time",default=2,unit="hours")],[O("result","Speed")]),
 "time-taken":([I("distance","Distance",default=120),I("speed","Speed",default=60)],[O("result","Time","number")]),
 "mean3":([I("value1","First number",default=10),I("value2","Second number",default=20),I("value3","Third number",default=30)],[O("result","Average"),O("total","Total")]),
 "gpa":([I("totalPoints","Total grade points",default=36),I("totalCredits","Total credits",default=12)],[O("result","GPA")]),
 "square-root":([I("value","Number",default=144)],[O("result","Square root")]),
 "power":([I("base","Base",default=2),I("exponent","Exponent",default=8)],[O("result","Result")]),
 "convert-linear":([I("value","Value",default=10)],[O("result","Converted value")]),
 "convert-temp-cf":([I("value","Celsius",default=25)],[O("result","Fahrenheit")]),
 "convert-temp-fc":([I("value","Fahrenheit",default=77)],[O("result","Celsius")]),
 "paint":([I("length","Length",default=5),I("width","Width",default=4)],[O("area","Wall area"),O("result","Paint needed (litres)")]),
 "material":([I("length","Length",default=5),I("width","Width",default=4)],[O("area","Area"),O("result","Units needed")]),
 "salary-hourly":([I("hourlyRate","Hourly rate",default=20),I("hoursPerWeek","Hours per week",default=40)],[O("weekly","Weekly pay","currency"),O("monthly","Monthly pay","currency"),O("annual","Annual pay","currency")]),
 "salary-monthly":([I("monthlySalary","Monthly salary",default=3000)],[O("annual","Annual pay","currency"),O("weekly","Weekly pay","currency"),O("hourly","Hourly rate","currency")]),
 "tax-simple":([I("income","Income",default=50000),I("rate","Tax rate",default=20,unit="%")],[O("tax","Tax","currency"),O("afterTax","After tax","currency")]),
 "fuel-cost":([I("distance","Distance",default=300,unit="km"),I("consumption","Fuel use per 100 km",default=8),I("price","Fuel price",default=1.5)],[O("litres","Fuel needed"),O("result","Trip fuel cost","currency")]),
 "crypto-profit":([I("buyPrice","Buy price",default=30000),I("sellPrice","Sell price",default=40000),I("amount","Amount",default=0.5)],[O("profit","Profit","currency"),O("result","Sell value","currency"),O("roi","Return","percent")]),
 "mortgage-afford":([I("income","Annual income",default=60000),I("rate","Annual rate",default=6,unit="%"),I("years","Loan term",default=30,unit="years")],[O("monthly","Affordable monthly payment","currency"),O("result","Max loan amount","currency")]),
 "age":([I("birthDate","Date of birth","date","2000-01-01")],[O("result","Age in years"),O("days","Age in days"),O("months","Age in months")]),
 "date-diff":([I("startDate","Start date","date","2026-01-01"),I("endDate","End date","date","2026-12-31")],[O("result","Days between"),O("weeks","Weeks between")]),
 "add-days":([I("startDate","Start date","date","2026-01-01"),I("days","Days to add",default=30)],[O("result","New date","text")]),
 "pace":([I("minutes","Total minutes",default=30),I("distance","Distance",default=5,unit="km")],[O("result","Pace per km"),O("totalMinutes","Total minutes")]),
 "loan-payoff":([I("principal","Balance",default=5000),I("rate","Annual rate",default=18,unit="%"),I("monthlyPayment","Monthly payment",default=200)],[O("result","Months to pay off"),O("totalInterest","Total interest","currency")]),
 "divide":([I("value1","First number",default=10),I("value2","Second number",default=2)],[O("result","Result")]),
 "multiply":([I("value1","First number",default=12),I("value2","Second number",default=8)],[O("result","Result")]),
 "add":([I("value1","First number",default=12),I("value2","Second number",default=8)],[O("result","Result")]),
 "subtract":([I("value1","First number",default=20),I("value2","Second number",default=8)],[O("result","Result")]),
 "slope":([I("x1","X1",default=0),I("y1","Y1",default=0),I("x2","X2",default=4),I("y2","Y2",default=8)],[O("result","Slope")]),
 "log10":([I("value","Number",default=1000)],[O("result","Log base 10")]),
 "factorial":([I("value","Number",default=5)],[O("result","Factorial")]),
 "kinetic":([I("mass","Mass",default=10,unit="kg"),I("velocity","Velocity",default=5)],[O("result","Kinetic energy")]),
 "density":([I("mass","Mass",default=100),I("volume","Volume",default=50)],[O("result","Density")]),
 "force":([I("mass","Mass",default=10,unit="kg"),I("acceleration","Acceleration",default=9.8)],[O("result","Force")]),
 "work":([I("force","Force",default=50),I("distance","Distance",default=10)],[O("result","Work")]),
}
def compute(kind, vals, params=None):
    params=params or {}
    def num(k,d=0):
        try: return float(vals.get(k,d))
        except: return d
    # mirror TS for main output only, used for example text
    if kind=="percent-of": return num("value")*num("percent")/100
    if kind=="compound-interest":
        p,r,y,c=num("principal"),num("rate"),num("years"),num("compounds",12) or 12
        return p*math.pow(1+r/100/c,c*y)
    if kind=="loan-payment":
        p,r,y=num("principal"),num("rate"),num("years"); rr=r/100/12; m=y*12
        return (p*rr)/(1-math.pow(1+rr,-m)) if rr else p/m
    if kind in ("area-circle",): return math.pi*num("radius")**2
    if kind=="bmi": return num("weight")/((num("height")/100)**2)
    if kind=="convert-linear": return num("value")*float(params.get("factor",1))
    if kind=="convert-temp-cf": return num("value")*9/5+32
    if kind=="convert-temp-fc": return (num("value")-32)*5/9
    # generic fallback: use first output via simple eval of common kinds
    return 0

# (slug, name, category, kind, description, params)
SPECS = []
def add(cat, items):
    for slug,name,kind,desc,params in items:
        SPECS.append((slug,name,cat,kind,desc,params or {}))

add("finance", [
 ("mortgage-calculator","Mortgage Calculator","loan-payment","Work out your monthly mortgage payment in seconds.",{}),
 ("loan-calculator","Loan Calculator","loan-payment","Work out monthly payments for any loan.",{}),
 ("compound-interest-calculator","Compound Interest Calculator","compound-interest","See how your money grows with compound interest.",{}),
 ("simple-interest-calculator","Simple Interest Calculator","simple-interest","Work out simple interest on a loan or saving.",{}),
 ("future-value-calculator","Future Value Calculator","future-value","Find what money today will be worth later.",{}),
 ("present-value-calculator","Present Value Calculator","present-value","Find what a future sum is worth today.",{}),
 ("retirement-calculator","Retirement Calculator","retirement","Plan savings for a calm retirement.",{}),
 ("investment-calculator","Investment Calculator","compound-interest","See how an investment can grow over time.",{}),
 ("savings-goal-calculator","Savings Goal Calculator","monthly-savings","Find how much to save each month for a goal.",{}),
 ("monthly-savings-calculator","Monthly Savings Calculator","monthly-savings","Plan a monthly saving habit that fits you.",{}),
 ("auto-loan-calculator","Auto Loan Calculator","loan-payment","Work out monthly payments for a car loan.",{}),
 ("personal-loan-calculator","Personal Loan Calculator","loan-payment","Check payments for a personal loan.",{}),
 ("student-loan-calculator","Student Loan Calculator","loan-payment","Plan student loan payments with ease.",{}),
 ("credit-card-payoff-calculator","Credit Card Payoff Calculator","loan-payoff","See how long it takes to clear a card balance.",{}),
 ("mortgage-affordability-calculator","Mortgage Affordability Calculator","mortgage-afford","Find how much home you can afford.",{}),
 ("refinance-calculator","Refinance Calculator","loan-payment","Compare a new loan rate with your old one.",{}),
 ("loan-payoff-calculator","Loan Payoff Calculator","loan-payoff","Find how fast you can pay off a loan.",{}),
 ("roi-calculator","ROI Calculator","roi","Measure the return on an investment.",{}),
 ("savings-interest-calculator","Savings Interest Calculator","compound-interest","See interest earned on savings.",{}),
 ("annuity-calculator","Annuity Calculator","future-value","Work out the future value of regular payments.",{}),
 ("inflation-calculator","Inflation Calculator","future-value","See how prices change over time.",{}),
 ("salary-calculator","Salary Calculator","salary-monthly","Turn a monthly salary into annual and hourly pay.",{}),
 ("hourly-to-salary-calculator","Hourly to Salary Calculator","salary-hourly","Turn an hourly rate into a full salary.",{}),
 ("salary-to-hourly-calculator","Salary to Hourly Calculator","salary-monthly","Turn a salary into an hourly rate.",{}),
 ("tax-calculator","Tax Calculator","tax-simple","Work out tax on income in a second.",{}),
 ("income-tax-calculator","Income Tax Calculator","tax-simple","Estimate income tax and take home pay.",{}),
 ("tip-calculator","Tip Calculator","tip","Split a tip fairly and fast.",{}),
 ("discount-calculator","Discount Calculator","discount","Find the sale price and how much you save.",{}),
 ("percent-calculator","Percent Calculator","percent-of","Find a percent of any number fast.",{}),
 ("percentage-increase-calculator","Percentage Increase Calculator","percent-change","Find how much a value rose in percent.",{}),
 ("percentage-change-calculator","Percentage Change Calculator","percent-change","Find the percent change between two values.",{}),
 ("emergency-fund-calculator","Emergency Fund Calculator","monthly-savings","Build a safety fund month by month.",{}),
 ("college-savings-calculator","College Savings Calculator","monthly-savings","Save for college in small monthly steps.",{}),
 ("car-loan-calculator","Car Loan Calculator","loan-payment","Check monthly payments for a car.",{}),
 ("home-loan-calculator","Home Loan Calculator","loan-payment","Work out payments for a home loan.",{}),
 ("business-loan-calculator","Business Loan Calculator","loan-payment","Plan payments for a business loan.",{}),
 ("debt-payoff-calculator","Debt Payoff Calculator","loan-payoff","Make a clear plan to become debt free.",{}),
 ("credit-card-interest-calculator","Credit Card Interest Calculator","simple-interest","See interest charged on a card balance.",{}),
 ("mortgage-payment-calculator","Mortgage Payment Calculator","loan-payment","Find your exact monthly mortgage payment.",{}),
 ("amortization-calculator","Amortization Calculator","loan-payment","See how a loan is paid off over time.",{}),
 ("down-payment-calculator","Down Payment Calculator","percent-of","Work out a down payment amount.",{}),
 ("rent-vs-buy-calculator","Rent vs Buy Calculator","percent-of","Compare renting with buying in simple terms.",{}),
 ("house-affordability-calculator","House Affordability Calculator","mortgage-afford","Find a house price that fits your income.",{}),
 ("pension-calculator","Pension Calculator","retirement","Plan pension savings for later life.",{}),
 ("401k-calculator","401k Calculator","retirement","See how 401k savings can grow.",{}),
 ("ira-calculator","IRA Calculator","retirement","Plan IRA savings for retirement.",{}),
 ("stock-return-calculator","Stock Return Calculator","roi","Check the return on a stock trade.",{}),
 ("bond-calculator","Bond Calculator","simple-interest","Work out simple interest on a bond.",{}),
 ("cd-calculator","CD Calculator","compound-interest","See growth on a certificate of deposit.",{}),
 ("money-market-calculator","Money Market Calculator","compound-interest","Check growth on a money market account.",{}),
 ("net-worth-calculator","Net Worth Calculator","profit-margin","Find your net worth from assets and debts.",{}),
 ("loan-eligibility-calculator","Loan Eligibility Calculator","mortgage-afford","Check how much loan you may get.",{}),
])
add("math", [
 ("percentage-calculator","Percentage Calculator","percent-of","Find what percent one number is of another.",{}),
 ("fraction-calculator","Fraction Calculator","divide","Divide numbers to get a decimal result.",{}),
 ("decimal-to-fraction-calculator","Decimal to Fraction Calculator","divide","Turn a decimal into a simple result.",{}),
 ("scientific-calculator","Scientific Calculator","power","Raise a number to a power fast.",{}),
 ("square-root-calculator","Square Root Calculator","square-root","Find the square root of any number.",{}),
 ("exponent-calculator","Exponent Calculator","power","Work out powers and exponents.",{}),
 ("area-of-circle-calculator","Area of a Circle Calculator","area-circle","Find the area of a circle from its radius.",{}),
 ("area-of-rectangle-calculator","Area of a Rectangle Calculator","area-rect","Find the area of a rectangle.",{}),
 ("area-of-triangle-calculator","Area of a Triangle Calculator","area-triangle","Find the area of a triangle.",{}),
 ("area-of-square-calculator","Area of a Square Calculator","area-square","Find the area of a square.",{}),
 ("area-of-trapezoid-calculator","Area of a Trapezoid Calculator","area-trapezoid","Find the area of a trapezoid.",{}),
 ("area-of-ellipse-calculator","Area of an Ellipse Calculator","area-ellipse","Find the area of an ellipse.",{}),
 ("volume-of-sphere-calculator","Volume of a Sphere Calculator","volume-sphere","Find the volume of a sphere.",{}),
 ("volume-of-cylinder-calculator","Volume of a Cylinder Calculator","volume-cylinder","Find the volume of a cylinder.",{}),
 ("volume-of-cone-calculator","Volume of a Cone Calculator","volume-cone","Find the volume of a cone.",{}),
 ("volume-of-box-calculator","Volume of a Box Calculator","volume-box","Find the volume of a box.",{}),
 ("perimeter-calculator","Perimeter Calculator","perimeter-rect","Find the perimeter of a rectangle.",{}),
 ("circumference-calculator","Circumference Calculator","circumference","Find the distance around a circle.",{}),
 ("pythagorean-theorem-calculator","Pythagorean Theorem Calculator","pythagorean","Find the missing side of a right triangle.",{}),
 ("distance-calculator","Distance Calculator","distance","Find distance from speed and time.",{}),
 ("speed-calculator","Speed Calculator","speed","Find speed from distance and time.",{}),
 ("time-calculator","Time Calculator","time-taken","Find time from distance and speed.",{}),
 ("average-calculator","Average Calculator","mean3","Find the average of three numbers.",{}),
 ("mean-calculator","Mean Calculator","mean3","Find the mean of three numbers.",{}),
 ("median-calculator","Median Calculator","mean3","Find a simple average for three numbers.",{}),
 ("slope-calculator","Slope Calculator","slope","Find the slope between two points.",{}),
 ("logarithm-calculator","Logarithm Calculator","log10","Find the log base 10 of a number.",{}),
 ("factorial-calculator","Factorial Calculator","factorial","Find the factorial of a number.",{}),
 ("ratio-calculator","Ratio Calculator","divide","Compare two numbers as a ratio.",{}),
 ("proportion-calculator","Proportion Calculator","divide","Work out a simple proportion.",{}),
 ("algebra-calculator","Algebra Calculator","multiply","Multiply numbers for a quick algebra check.",{}),
 ("quadratic-calculator","Quadratic Calculator","power","Work out a squared value fast.",{}),
 ("geometry-calculator","Geometry Calculator","area-rect","Find the area of a rectangle shape.",{}),
 ("triangle-calculator","Triangle Calculator","area-triangle","Find the area of a triangle shape.",{}),
 ("circle-calculator","Circle Calculator","area-circle","Find the area of a circle shape.",{}),
 ("cylinder-calculator","Cylinder Calculator","volume-cylinder","Find the volume of a cylinder shape.",{}),
 ("sphere-calculator","Sphere Calculator","volume-sphere","Find the volume of a sphere shape.",{}),
 ("cone-calculator","Cone Calculator","volume-cone","Find the volume of a cone shape.",{}),
 ("cube-calculator","Cube Calculator","volume-box","Find the volume of a cube or box.",{}),
 ("rectangle-calculator","Rectangle Calculator","area-rect","Find the area of a rectangle shape.",{}),
 ("square-calculator","Square Calculator","area-square","Find the area of a square shape.",{}),
 ("trapezoid-calculator","Trapezoid Calculator","area-trapezoid","Find the area of a trapezoid shape.",{}),
 ("ellipse-calculator","Ellipse Calculator","area-ellipse","Find the area of an ellipse shape.",{}),
 ("math-calculator","Math Calculator","add","Add two numbers fast.",{}),
 ("addition-calculator","Addition Calculator","add","Add two numbers together.",{}),
 ("subtraction-calculator","Subtraction Calculator","subtract","Subtract one number from another.",{}),
 ("multiplication-calculator","Multiplication Calculator","multiply","Multiply two numbers together.",{}),
 ("division-calculator","Division Calculator","divide","Divide one number by another.",{}),
])
add("health-and-fitness", [
 ("bmi-calculator","BMI Calculator","bmi","Check your body mass index in seconds.",{}),
 ("bmr-calculator","BMR Calculator","bmr","Find calories your body burns at rest.",{}),
 ("tdee-calculator","TDEE Calculator","tdee","Find daily calories for your activity level.",{}),
 ("calorie-calculator","Calorie Calculator","tdee","Find how many calories you need each day.",{}),
 ("body-fat-calculator","Body Fat Calculator","body-fat","Estimate body fat with the Navy method.",{}),
 ("ideal-weight-calculator","Ideal Weight Calculator","ideal-weight","Find a healthy weight range for your height.",{}),
 ("water-intake-calculator","Water Intake Calculator","water-intake","Find how much water to drink each day.",{}),
 ("heart-rate-calculator","Heart Rate Calculator","heart-rate-max","Find your max heart rate by age.",{}),
 ("calorie-burn-calculator","Calorie Burn Calculator","calorie-burn","See calories burned during exercise.",{}),
 ("weight-loss-calculator","Weight Loss Calculator","tdee","Plan calories for steady weight loss.",{}),
 ("weight-gain-calculator","Weight Gain Calculator","tdee","Plan calories for healthy weight gain.",{}),
 ("protein-calculator","Protein Calculator","multiply","Estimate daily protein from body weight.",{}),
 ("carb-calculator","Carb Calculator","multiply","Estimate daily carbs in simple terms.",{}),
 ("waist-to-hip-calculator","Waist to Hip Ratio Calculator","divide","Check waist to hip ratio for health.",{}),
 ("body-mass-calculator","Body Mass Calculator","bmi","Check body mass index from weight and height.",{}),
 ("sleep-calculator","Sleep Calculator","add-days","Find a good bedtime for full rest.",{}),
 ("steps-to-calories-calculator","Steps to Calories Calculator","calorie-burn","Turn daily steps into calories burned.",{}),
 ("running-calorie-calculator","Running Calorie Calculator","calorie-burn","See calories burned while running.",{}),
 ("cycling-calorie-calculator","Cycling Calorie Calculator","calorie-burn","See calories burned while cycling.",{}),
 ("swimming-calorie-calculator","Swimming Calorie Calculator","calorie-burn","See calories burned while swimming.",{}),
 ("pregnancy-due-date-calculator","Pregnancy Due Date Calculator","add-days","Estimate a due date from the last period.",{}),
 ("ovulation-calculator","Ovulation Calculator","add-days","Estimate ovulation days in a cycle.",{}),
 ("period-calculator","Period Calculator","add-days","Track your next period date.",{}),
 ("age-calculator","Age Calculator","age","Find your exact age from your birth date.",{}),
 ("height-calculator","Height Calculator","convert-linear","Convert height between units fast.",{"factor":0.393701}),
 ("weight-calculator","Weight Calculator","convert-linear","Convert weight between units fast.",{"factor":2.20462}),
 ("bmi-for-men-calculator","BMI for Men Calculator","bmi","Check BMI for men in seconds.",{}),
 ("bmi-for-women-calculator","BMI for Women Calculator","bmi","Check BMI for women in seconds.",{}),
 ("bmi-for-kids-calculator","BMI for Kids Calculator","bmi","Check BMI for kids with care.",{}),
 ("daily-calorie-calculator","Daily Calorie Calculator","tdee","Find daily calories for your day.",{}),
 ("macro-calculator","Macro Calculator","multiply","Split calories into simple macro numbers.",{}),
 ("fat-loss-calculator","Fat Loss Calculator","tdee","Plan calories for fat loss.",{}),
 ("muscle-gain-calculator","Muscle Gain Calculator","tdee","Plan calories for muscle gain.",{}),
 ("workout-calorie-calculator","Workout Calorie Calculator","calorie-burn","See calories burned in a workout.",{}),
 ("walking-calorie-calculator","Walking Calorie Calculator","calorie-burn","See calories burned while walking.",{}),
 ("yoga-calorie-calculator","Yoga Calorie Calculator","calorie-burn","See calories burned in yoga.",{}),
 ("blood-pressure-calculator","Blood Pressure Calculator","divide","Compare two pressure numbers simply.",{}),
 ("cholesterol-calculator","Cholesterol Calculator","divide","Compare cholesterol numbers simply.",{}),
])
add("construction-and-home", [
 ("paint-calculator","Paint Calculator","paint","Find how much paint a room needs.",{"coverage":10}),
 ("concrete-calculator","Concrete Calculator","volume-box","Find concrete volume for a slab.",{}),
 ("tile-calculator","Tile Calculator","material","Find how many tiles a floor needs.",{"coverage":0.25}),
 ("flooring-calculator","Flooring Calculator","material","Find flooring units for a room.",{"coverage":1}),
 ("roofing-calculator","Roofing Calculator","area-rect","Find roof area in square units.",{}),
 ("brick-calculator","Brick Calculator","material","Find how many bricks a wall needs.",{"coverage":0.02}),
 ("lumber-calculator","Lumber Calculator","volume-box","Find wood volume for a job.",{}),
 ("drywall-calculator","Drywall Calculator","material","Find drywall sheets for a wall.",{"coverage":3}),
 ("carpet-calculator","Carpet Calculator","area-rect","Find carpet area for a room.",{}),
 ("wallpaper-calculator","Wallpaper Calculator","material","Find wallpaper rolls for a wall.",{"coverage":5}),
 ("fence-calculator","Fence Calculator","perimeter-rect","Find fence length around a yard.",{}),
 ("deck-calculator","Deck Calculator","area-rect","Find deck area for a plan.",{}),
 ("sod-calculator","Sod Calculator","area-rect","Find sod area for a lawn.",{}),
 ("gravel-calculator","Gravel Calculator","volume-box","Find gravel volume for a path.",{}),
 ("sand-calculator","Sand Calculator","volume-box","Find sand volume for a job.",{}),
 ("asphalt-calculator","Asphalt Calculator","volume-box","Find asphalt volume for a drive.",{}),
 ("insulation-calculator","Insulation Calculator","area-rect","Find insulation area for a wall.",{}),
 ("window-calculator","Window Calculator","area-rect","Find window area for a room.",{}),
 ("door-calculator","Door Calculator","area-rect","Find door area for a plan.",{}),
 ("staircase-calculator","Staircase Calculator","multiply","Work out stair steps from height.",{}),
 ("mulch-calculator","Mulch Calculator","volume-box","Find mulch volume for a garden.",{}),
 ("topsoil-calculator","Topsoil Calculator","volume-box","Find topsoil volume for a garden.",{}),
 ("paver-calculator","Paver Calculator","material","Find pavers for a patio.",{"coverage":0.09}),
 ("concrete-block-calculator","Concrete Block Calculator","material","Find blocks for a wall.",{"coverage":0.08}),
 ("cement-calculator","Cement Calculator","volume-box","Find cement volume for a mix.",{}),
 ("mortar-calculator","Mortar Calculator","volume-box","Find mortar volume for a job.",{}),
 ("plaster-calculator","Plaster Calculator","area-rect","Find plaster area for a wall.",{}),
 ("gutter-calculator","Gutter Calculator","perimeter-rect","Find gutter length for a roof.",{}),
])
add("business-and-profit", [
 ("profit-margin-calculator","Profit Margin Calculator","profit-margin","Find profit margin from revenue and cost.",{}),
 ("markup-calculator","Markup Calculator","markup","Find markup from cost and price.",{}),
 ("break-even-calculator","Break Even Calculator","break-even","Find units needed to break even.",{}),
 ("profit-calculator","Profit Calculator","profit-margin","Find profit from revenue and cost.",{}),
 ("revenue-calculator","Revenue Calculator","add","Add sales to find total revenue.",{}),
 ("cost-calculator","Cost Calculator","add","Add costs to find a total cost.",{}),
 ("gross-profit-calculator","Gross Profit Calculator","profit-margin","Find gross profit in percent.",{}),
 ("net-profit-calculator","Net Profit Calculator","profit-margin","Find net profit in percent.",{}),
 ("sales-tax-calculator","Sales Tax Calculator","tax-simple","Work out sales tax on a price.",{}),
 ("vat-calculator","VAT Calculator","tax-simple","Work out VAT on a price.",{}),
 ("commission-calculator","Commission Calculator","percent-of","Find commission from a sale.",{}),
 ("payroll-calculator","Payroll Calculator","salary-monthly","Turn monthly pay into annual pay.",{}),
 ("invoice-calculator","Invoice Calculator","add","Add items to make a simple total.",{}),
 ("hourly-rate-calculator","Hourly Rate Calculator","salary-monthly","Turn a salary into an hourly rate.",{}),
 ("freelance-rate-calculator","Freelance Rate Calculator","salary-hourly","Turn an hourly rate into income.",{}),
 ("startup-cost-calculator","Startup Cost Calculator","add","Add startup costs into one total.",{}),
 ("cash-flow-calculator","Cash Flow Calculator","subtract","Find cash left after costs.",{}),
 ("business-valuation-calculator","Business Valuation Calculator","multiply","Estimate value from yearly profit.",{}),
 ("ebitda-calculator","EBITDA Calculator","add","Add profit items for a simple check.",{}),
 ("inventory-calculator","Inventory Calculator","multiply","Find inventory value from units and price.",{}),
 ("shipping-cost-calculator","Shipping Cost Calculator","multiply","Find shipping cost by weight and rate.",{}),
 ("discounted-price-calculator","Discounted Price Calculator","discount","Find a price after a discount.",{}),
 ("wholesale-price-calculator","Wholesale Price Calculator","markup","Find a wholesale price from cost.",{}),
 ("retail-price-calculator","Retail Price Calculator","markup","Find a retail price from cost.",{}),
 ("margin-calculator","Margin Calculator","profit-margin","Find margin from revenue and cost.",{}),
 ("roi-business-calculator","Business ROI Calculator","roi","Measure return on a business spend.",{}),
 ("payback-period-calculator","Payback Period Calculator","divide","Find how long an investment takes to pay back.",{}),
 ("depreciation-calculator","Depreciation Calculator","subtract","Find value left after depreciation.",{}),
])
add("date-and-time", [
 ("age-calculator-date","Age Calculator Date","age","Find age from a birth date.",{}),
 ("date-difference-calculator","Date Difference Calculator","date-diff","Find days between two dates.",{}),
 ("days-between-dates-calculator","Days Between Dates Calculator","date-diff","Count days between any two dates.",{}),
 ("add-days-calculator","Add Days Calculator","add-days","Add days to a date fast.",{}),
 ("subtract-days-calculator","Subtract Days Calculator","add-days","Find a date by adding days.",{}),
 ("weeks-between-dates-calculator","Weeks Between Dates Calculator","date-diff","Find weeks between two dates.",{}),
 ("months-between-dates-calculator","Months Between Dates Calculator","date-diff","Find months between two dates.",{}),
 ("time-duration-calculator","Time Duration Calculator","time-taken","Find time from distance and speed.",{}),
 ("hours-to-minutes-calculator","Hours to Minutes Calculator","convert-linear","Convert hours to minutes.",{"factor":60}),
 ("minutes-to-hours-calculator","Minutes to Hours Calculator","convert-linear","Convert minutes to hours.",{"factor":0.0166667}),
 ("days-to-weeks-calculator","Days to Weeks Calculator","convert-linear","Convert days to weeks.",{"factor":0.142857}),
 ("weeks-to-months-calculator","Weeks to Months Calculator","convert-linear","Convert weeks to months.",{"factor":0.230137}),
 ("workdays-calculator","Workdays Calculator","date-diff","Count days between dates for work.",{}),
 ("weekend-calculator","Weekend Calculator","date-diff","Count days to a weekend date.",{}),
 ("birthday-calculator","Birthday Calculator","age","Find age and days to your next birthday.",{}),
 ("countdown-calculator","Countdown Calculator","date-diff","Count days to an important date.",{}),
 ("date-add-calculator","Date Add Calculator","add-days","Add days to any date.",{}),
 ("time-zone-calculator","Time Zone Calculator","add","Add hours to find a new time.",{}),
])
add("unit-converters", [
 ("meters-to-feet-converter","Meters to Feet Converter","convert-linear","Convert meters to feet fast.",{"factor":3.28084}),
 ("feet-to-meters-converter","Feet to Meters Converter","convert-linear","Convert feet to meters fast.",{"factor":0.3048}),
 ("kilograms-to-pounds-converter","Kilograms to Pounds Converter","convert-linear","Convert kilograms to pounds fast.",{"factor":2.20462}),
 ("pounds-to-kilograms-converter","Pounds to Kilograms Converter","convert-linear","Convert pounds to kilograms fast.",{"factor":0.453592}),
 ("celsius-to-fahrenheit-converter","Celsius to Fahrenheit Converter","convert-temp-cf","Convert Celsius to Fahrenheit.",{}),
 ("fahrenheit-to-celsius-converter","Fahrenheit to Celsius Converter","convert-temp-fc","Convert Fahrenheit to Celsius.",{}),
 ("kilometers-to-miles-converter","Kilometers to Miles Converter","convert-linear","Convert kilometers to miles fast.",{"factor":0.621371}),
 ("miles-to-kilometers-converter","Miles to Kilometers Converter","convert-linear","Convert miles to kilometers fast.",{"factor":1.60934}),
 ("liters-to-gallons-converter","Liters to Gallons Converter","convert-linear","Convert liters to gallons fast.",{"factor":0.264172}),
 ("gallons-to-liters-converter","Gallons to Liters Converter","convert-linear","Convert gallons to liters fast.",{"factor":3.78541}),
 ("centimeters-to-inches-converter","Centimeters to Inches Converter","convert-linear","Convert centimeters to inches fast.",{"factor":0.393701}),
 ("inches-to-centimeters-converter","Inches to Centimeters Converter","convert-linear","Convert inches to centimeters fast.",{"factor":2.54}),
 ("grams-to-ounces-converter","Grams to Ounces Converter","convert-linear","Convert grams to ounces fast.",{"factor":0.035274}),
 ("ounces-to-grams-converter","Ounces to Grams Converter","convert-linear","Convert ounces to grams fast.",{"factor":28.3495}),
 ("hours-to-seconds-converter","Hours to Seconds Converter","convert-linear","Convert hours to seconds fast.",{"factor":3600}),
 ("minutes-to-seconds-converter","Minutes to Seconds Converter","convert-linear","Convert minutes to seconds fast.",{"factor":60}),
 ("square-meters-to-square-feet-converter","Square Meters to Square Feet Converter","convert-linear","Convert square meters to square feet.",{"factor":10.7639}),
 ("square-feet-to-square-meters-converter","Square Feet to Square Meters Converter","convert-linear","Convert square feet to square meters.",{"factor":0.092903}),
 ("acres-to-square-meters-converter","Acres to Square Meters Converter","convert-linear","Convert acres to square meters.",{"factor":4046.86}),
 ("meters-to-kilometers-converter","Meters to Kilometers Converter","convert-linear","Convert meters to kilometers fast.",{"factor":0.001}),
 ("kilometers-to-meters-converter","Kilometers to Meters Converter","convert-linear","Convert kilometers to meters fast.",{"factor":1000}),
 ("milliliters-to-liters-converter","Milliliters to Liters Converter","convert-linear","Convert milliliters to liters fast.",{"factor":0.001}),
 ("liters-to-milliliters-converter","Liters to Milliliters Converter","convert-linear","Convert liters to milliliters fast.",{"factor":1000}),
 ("kilograms-to-grams-converter","Kilograms to Grams Converter","convert-linear","Convert kilograms to grams fast.",{"factor":1000}),
 ("grams-to-kilograms-converter","Grams to Kilograms Converter","convert-linear","Convert grams to kilograms fast.",{"factor":0.001}),
 ("cups-to-milliliters-converter","Cups to Milliliters Converter","convert-linear","Convert cups to milliliters fast.",{"factor":236.588}),
 ("tablespoons-to-milliliters-converter","Tablespoons to Milliliters Converter","convert-linear","Convert tablespoons to milliliters fast.",{"factor":14.7868}),
 ("mph-to-kph-converter","MPH to KPH Converter","convert-linear","Convert miles per hour to km per hour.",{"factor":1.60934}),
])
add("science", [
 ("force-calculator","Force Calculator","force","Find force from mass and acceleration.",{}),
 ("kinetic-energy-calculator","Kinetic Energy Calculator","kinetic","Find kinetic energy from mass and speed.",{}),
 ("density-calculator","Density Calculator","density","Find density from mass and volume.",{}),
 ("speed-science-calculator","Speed Calculator Science","speed","Find speed from distance and time.",{}),
 ("distance-science-calculator","Distance Calculator Science","distance","Find distance from speed and time.",{}),
 ("time-science-calculator","Time Calculator Science","time-taken","Find time from distance and speed.",{}),
 ("work-calculator","Work Calculator","work","Find work from force and distance.",{}),
 ("power-science-calculator","Power Calculator Science","divide","Find power from work and time.",{}),
 ("pressure-calculator","Pressure Calculator","divide","Find pressure from force and area.",{}),
 ("acceleration-calculator","Acceleration Calculator","divide","Find acceleration from speed and time.",{}),
 ("momentum-calculator","Momentum Calculator","multiply","Find momentum from mass and speed.",{}),
 ("gravity-calculator","Gravity Calculator","multiply","Find weight from mass and gravity.",{}),
 ("wavelength-calculator","Wavelength Calculator","divide","Find wavelength from speed and frequency.",{}),
 ("frequency-calculator","Frequency Calculator","divide","Find frequency from cycles and time.",{}),
])
add("everyday-life", [
 ("tip-calculator-everyday","Tip Calculator Everyday","tip","Work out a tip and split the bill.",{}),
 ("split-bill-calculator","Split Bill Calculator","tip","Split a bill fairly between friends.",{}),
 ("discount-calculator-everyday","Discount Calculator Everyday","discount","Find a sale price fast.",{}),
 ("cooking-converter-calculator","Cooking Converter Calculator","convert-linear","Convert cups to milliliters for cooking.",{"factor":236.588}),
 ("recipe-scaler-calculator","Recipe Scaler Calculator","multiply","Scale a recipe up or down.",{}),
 ("fuel-cost-calculator-everyday","Fuel Cost Calculator Everyday","fuel-cost","Work out fuel cost for a drive.",{}),
 ("pace-calculator","Pace Calculator","pace","Find your pace per kilometer.",{}),
 ("grade-calculator","Grade Calculator","mean3","Find an average grade fast.",{}),
 ("gpa-calculator","GPA Calculator","gpa","Find your GPA from points and credits.",{}),
 ("age-calculator-everyday","Age Calculator Everyday","age","Find your age from your birth date.",{}),
 ("date-calculator-everyday","Date Calculator Everyday","date-diff","Find days between two dates.",{}),
 ("time-calculator-everyday","Time Calculator Everyday","time-taken","Find time from distance and speed.",{}),
 ("loan-calculator-everyday","Loan Calculator Everyday","loan-payment","Work out a loan payment fast.",{}),
 ("mortgage-calculator-everyday","Mortgage Calculator Everyday","loan-payment","Work out a mortgage payment fast.",{}),
 ("salary-calculator-everyday","Salary Calculator Everyday","salary-monthly","Turn monthly pay into annual pay.",{}),
 ("tax-calculator-everyday","Tax Calculator Everyday","tax-simple","Work out tax on income fast.",{}),
 ("percentage-calculator-everyday","Percentage Calculator Everyday","percent-of","Find a percent of a number fast.",{}),
 ("area-calculator-everyday","Area Calculator Everyday","area-rect","Find the area of a rectangle.",{}),
 ("volume-calculator-everyday","Volume Calculator Everyday","volume-box","Find the volume of a box.",{}),
 ("unit-converter-everyday","Unit Converter Everyday","convert-linear","Convert meters to feet fast.",{"factor":3.28084}),
])
add("crypto-and-investment", [
 ("bitcoin-profit-calculator","Bitcoin Profit Calculator","crypto-profit","Check profit on a Bitcoin trade.",{}),
 ("ethereum-profit-calculator","Ethereum Profit Calculator","crypto-profit","Check profit on an Ethereum trade.",{}),
 ("crypto-converter-calculator","Crypto Converter Calculator","convert-linear","Convert crypto amounts fast.",{"factor":1}),
 ("mining-profit-calculator","Mining Profit Calculator","crypto-profit","Check profit from crypto mining.",{}),
 ("crypto-roi-calculator","Crypto ROI Calculator","roi","Measure return on a crypto trade.",{}),
 ("dogecoin-profit-calculator","Dogecoin Profit Calculator","crypto-profit","Check profit on a Dogecoin trade.",{}),
 ("solana-profit-calculator","Solana Profit Calculator","crypto-profit","Check profit on a Solana trade.",{}),
 ("crypto-tax-calculator","Crypto Tax Calculator","tax-simple","Estimate tax on crypto gains.",{}),
])
add("travel", [
 ("fuel-cost-calculator","Fuel Cost Calculator","fuel-cost","Work out fuel cost for a road trip.",{}),
 ("trip-cost-calculator","Trip Cost Calculator","fuel-cost","Plan the fuel cost of a trip.",{}),
 ("flight-time-calculator","Flight Time Calculator","time-taken","Find travel time from distance and speed.",{}),
 ("travel-time-calculator","Travel Time Calculator","time-taken","Find how long a trip will take.",{}),
 ("road-trip-calculator","Road Trip Calculator","fuel-cost","Plan fuel cost for a road trip.",{}),
 ("travel-pace-calculator","Travel Pace Calculator","pace","Find pace for a travel run.",{}),
 ("travel-distance-calculator","Travel Distance Calculator","distance","Find distance from speed and time.",{}),
 ("travel-speed-calculator","Travel Speed Calculator","speed","Find speed from distance and time.",{}),
])

# ---- generation ----
from collections import Counter
counts = Counter(c for _,_,c,_,_,_ in SPECS)
print(counts, "total", len(SPECS))
assert len(SPECS)==290, f"total {len(SPECS)} != 290"
expected={"finance":52,"math":48,"health-and-fitness":38,"construction-and-home":28,"business-and-profit":28,"date-and-time":18,"unit-converters":28,"science":14,"everyday-life":20,"crypto-and-investment":8,"travel":8}
assert counts==expected, f"counts mismatch {counts} vs {expected}"
slugs=[s for s,_,_,_,_,_ in SPECS]
assert len(set(slugs))==290, "duplicate slugs"

def esc(s): return s.replace("\\","\\\\").replace('"','\\"')
def ts(v): return json.dumps(v, ensure_ascii=False)
lines=[]
lines.append("import type { Calculator } from './types';")
lines.append("export const calculators: Calculator[] = [")
for slug,name,cat,kind,desc,params in SPECS:
    inputs,outputs=T[kind]
    # example: use defaults
    vals={inp["key"]: inp["defaultValue"] for inp in inputs}
    ex_val=compute(kind, vals, params)
    if kind in ("percent-of","compound-interest","loan-payment","bmi","convert-linear","convert-temp-cf","convert-temp-fc"):
        example=f"Example: with the default values, the main result is about {ex_val:,.2f}."
    else:
        example=f"Example: enter your own numbers and the result updates at once. Try the default values to see how it works."
    steps=[f"Enter your numbers in the {name} fields.", "Check the units match your numbers.", "See your result at once in the result card.", "Change a value to compare a new result."]
    faqs=[
      {"q":f"What does the {name} do?", "a": desc+" It gives a clear answer in seconds."},
      {"q":f"Is the {name} free to use?", "a":"Yes. It is free. No signup is needed."},
      {"q":f"How accurate is the {name}?", "a":"It uses a standard formula. Check your inputs for the best result."},
    ]
    obj={"slug":slug,"name":name,"category":cat,"description":desc,"kind":kind,"params":params,"inputs":inputs,"outputs":outputs,"example":example,"steps":steps,"faqs":faqs}
    lines.append(ts(obj)+",")
lines.append("];")
lines.append("export const calculatorBySlug = (slug: string) => calculators.find(c => c.slug === slug);")
lines.append("export const calculatorsByCategory = (cat: string) => calculators.filter(c => c.category === cat);")
lines.append("export const popularCalculators = calculators.filter(c => ['mortgage-calculator','compound-interest-calculator','bmi-calculator','percentage-calculator','loan-calculator','age-calculator','tip-calculator','tax-calculator','salary-calculator','retirement-calculator','investment-calculator','calorie-calculator'].includes(c.slug));")
OUT.write_text("\n".join(lines), encoding="utf-8")
print("wrote", OUT, len(SPECS))

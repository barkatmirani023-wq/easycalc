#!/usr/bin/env python3
"""Generate src/lib/calculators.ts for EasyCalc • 290 calculators"""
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
def _num(v, d=0):
    try:
        x = float(v)
        return x if x == x and abs(x) != float("inf") else d
    except Exception:
        return d

def compute(kind, vals, params=None):
    """Mirror of src/lib/formulas.ts • used only to build worked examples"""
    params = params or {}
    def num(k, d=0):
        return _num(vals.get(k, d), d)
    if kind == "percent-of":
        v, p = num("value"), num("percent")
        return {"result": v*p/100, "plus": v+v*p/100, "minus": v-v*p/100}
    if kind == "percent-change":
        o, nw = num("oldValue"), num("newValue")
        return {"result": (nw-o)/o*100 if o else 0, "difference": nw-o}
    if kind == "discount":
        pr, d = num("price"), num("discountPercent")
        return {"result": pr*(1-d/100), "saved": pr*d/100}
    if kind == "tip":
        b, t, ppl = num("bill"), num("tipPercent"), max(1, num("people", 1))
        return {"tip": b*t/100, "total": b*(1+t/100), "perPerson": b*(1+t/100)/ppl}
    if kind == "simple-interest":
        return {"interest": num("principal")*num("rate")*num("years")/100, "total": num("principal") + num("principal")*num("rate")*num("years")/100}
    if kind == "compound-interest":
        c = num("compounds", 12) or 12
        a = num("principal")*math.pow(1+num("rate")/100/c, c*num("years"))
        return {"total": a, "interest": a-num("principal")}
    if kind == "loan-payment":
        pr, r, y = num("principal"), num("rate"), num("years")
        rr = r/100/12; m = y*12
        pay = pr/m if rr == 0 else (pr*rr)/(1-math.pow(1+rr, -m))
        return {"monthly": pay, "total": pay*m, "interest": pay*m-pr}
    if kind == "future-value":
        tot = num("principal")*math.pow(1+num("rate")/100, num("years"))
        return {"total": tot, "interest": tot-num("principal")}
    if kind == "present-value":
        return {"result": num("futureValue")/math.pow(1+num("rate")/100, num("years"))}
    if kind == "monthly-savings":
        goal, r, y = num("goal"), num("rate")/100/12, num("years")
        m = y*12
        need = goal/m if r == 0 else goal*r/(math.pow(1+r, m)-1)
        return {"monthly": need, "total": need*m}
    if kind == "retirement":
        yrs = max(0, num("retireAge")-num("currentAge"))
        r = num("rate")/100/12; m = yrs*12
        ann = num("monthly")*m if r == 0 else num("monthly")*((math.pow(1+r, m)-1)/r)
        return {"total": ann + num("principal")*math.pow(1+num("rate")/100, yrs), "years": yrs}
    if kind == "roi":
        c, g = num("cost"), num("gain")
        return {"result": (g-c)/c*100 if c else 0, "profit": g-c}
    if kind == "profit-margin":
        rev, c = num("revenue"), num("cost")
        return {"result": (rev-c)/rev*100 if rev else 0, "profit": rev-c}
    if kind == "markup":
        c, pr = num("cost"), num("price")
        return {"result": (pr-c)/c*100 if c else 0, "profit": pr-c}
    if kind == "break-even":
        f, pr, vc = num("fixedCost"), num("price"), num("variableCost")
        return {"result": f/(pr-vc) if pr-vc else 0}
    if kind == "bmi":
        h = num("height")/100
        return {"result": num("weight")/(h*h) if h else 0}
    if kind == "bmr":
        g = str(vals.get("gender", "male"))
        base = 10*num("weight")+6.25*num("height")-5*num("age")
        return {"result": base-161 if g == "female" else base+5}
    if kind == "tdee":
        g = str(vals.get("gender", "male"))
        base = 10*num("weight")+6.25*num("height")-5*num("age")
        bmr = base-161 if g == "female" else base+5
        return {"bmr": bmr, "result": bmr*num("activity", 1.55)}
    if kind == "body-fat":
        waist, neck, h, hip = num("waist"), num("neck"), num("height"), num("hip")
        g = str(vals.get("gender", "male"))
        if g == "female":
            return {"result": 163.205*math.log10(waist+hip-neck)-97.684*math.log10(h)-78.387}
        return {"result": 86.01*math.log10(waist-neck)-70.041*math.log10(h)+36.76}
    if kind == "ideal-weight":
        over = max(0, num("height")/2.54-60)
        g = str(vals.get("gender", "male"))
        return {"result": 45.5+2.3*over if g == "female" else 50+2.3*over}
    if kind == "water-intake":
        return {"result": num("weight")*0.035}
    if kind == "heart-rate-max":
        return {"result": 220-num("age")}
    if kind == "calorie-burn":
        return {"result": num("met", 5)*num("weight")*num("minutes")/60}
    if kind == "area-circle":
        return {"result": math.pi*num("radius")**2}
    if kind == "area-rect":
        return {"result": num("length")*num("width")}
    if kind == "area-triangle":
        return {"result": 0.5*num("base")*num("height")}
    if kind == "area-square":
        return {"result": num("side")**2}
    if kind == "area-trapezoid":
        return {"result": 0.5*(num("base1")+num("base2"))*num("height")}
    if kind == "area-ellipse":
        return {"result": math.pi*num("radiusA")*num("radiusB")}
    if kind == "volume-box":
        return {"result": num("length")*num("width")*num("height")}
    if kind == "volume-sphere":
        return {"result": (4/3)*math.pi*num("radius")**3}
    if kind == "volume-cylinder":
        return {"result": math.pi*num("radius")**2*num("height")}
    if kind == "volume-cone":
        return {"result": (1/3)*math.pi*num("radius")**2*num("height")}
    if kind == "perimeter-rect":
        return {"result": 2*(num("length")+num("width"))}
    if kind == "circumference":
        return {"result": 2*math.pi*num("radius")}
    if kind == "pythagorean":
        return {"result": math.sqrt(num("a")**2+num("b")**2)}
    if kind == "distance":
        return {"result": num("speed")*num("time")}
    if kind == "speed":
        return {"result": num("distance")/num("time") if num("time") else 0}
    if kind == "time-taken":
        return {"result": num("distance")/num("speed") if num("speed") else 0}
    if kind == "mean3":
        tot = num("value1")+num("value2")+num("value3")
        return {"result": tot/3, "total": tot}
    if kind == "gpa":
        return {"result": num("totalPoints")/num("totalCredits") if num("totalCredits") else 0}
    if kind == "square-root":
        return {"result": math.sqrt(max(0, num("value")))}
    if kind == "power":
        return {"result": math.pow(num("base"), num("exponent"))}
    if kind == "convert-linear":
        return {"result": num("value")*float(params.get("factor", 1))}
    if kind == "convert-temp-cf":
        return {"result": num("value")*9/5+32}
    if kind == "convert-temp-fc":
        return {"result": (num("value")-32)*5/9}
    if kind == "paint":
        area = num("length")*num("width")
        return {"area": area, "result": area/float(params.get("coverage", 10))}
    if kind == "material":
        area = num("length")*num("width")
        return {"area": area, "result": math.ceil(area/float(params.get("coverage", 1)))}
    if kind == "salary-hourly":
        hr, h = num("hourlyRate"), num("hoursPerWeek")
        return {"weekly": hr*h, "monthly": hr*h*52/12, "annual": hr*h*52}
    if kind == "salary-monthly":
        m = num("monthlySalary")
        return {"annual": m*12, "weekly": m*12/52, "hourly": m*12/52/40}
    if kind == "tax-simple":
        inc, r = num("income"), num("rate")
        return {"tax": inc*r/100, "afterTax": inc*(1-r/100)}
    if kind == "fuel-cost":
        litres = num("distance")*num("consumption")/100
        return {"litres": litres, "result": litres*num("price")}
    if kind == "crypto-profit":
        buy, sell, amt = num("buyPrice"), num("sellPrice"), num("amount")
        return {"profit": (sell-buy)*amt, "result": sell*amt, "roi": (sell-buy)/buy*100 if buy else 0}
    if kind == "mortgage-afford":
        monthly = num("income")*0.28/12
        r = num("rate")/100/12; m = num("years")*12
        mx = monthly*m if r == 0 else monthly*(1-math.pow(1+r, -m))/r
        return {"monthly": monthly, "result": mx}
    if kind == "pace":
        return {"result": num("minutes")/num("distance") if num("distance") else 0, "totalMinutes": num("minutes")}
    if kind == "loan-payoff":
        bal, pay = num("principal"), num("monthlyPayment")
        r = num("rate")/100/12
        if pay <= bal*r:
            return {"result": 0, "totalInterest": 0}
        months = -math.log(1-bal*r/pay)/math.log(1+r)
        return {"result": months, "totalInterest": pay*months-bal}
    if kind == "divide":
        return {"result": num("value2")/num("value1") if num("value1") else 0}
    if kind == "multiply":
        return {"result": num("value1")*num("value2")}
    if kind == "add":
        return {"result": num("value1")+num("value2")}
    if kind == "subtract":
        return {"result": num("value1")-num("value2")}
    if kind == "slope":
        return {"result": (num("y2")-num("y1"))/(num("x2")-num("x1")) if num("x2")-num("x1") else 0}
    if kind == "log10":
        return {"result": math.log10(max(0.0001, num("value")))}
    if kind == "factorial":
        f = 1
        for i in range(2, min(20, int(num("value")))+1):
            f *= i
        return {"result": f}
    if kind == "kinetic":
        return {"result": 0.5*num("mass")*num("velocity")**2}
    if kind == "density":
        return {"result": num("mass")/num("volume") if num("volume") else 0}
    if kind == "force":
        return {"result": num("mass")*num("acceleration")}
    if kind == "work":
        return {"result": num("force")*num("distance")}
    return {}

# kind specific human content • short phrases • no sentence dots
import re
KIND_HOW = {
 "percent-of": "It takes the share you asked for from the full amount",
 "percent-change": "It weighs the new value against the old one as a percent",
 "discount": "It takes the discount off the first price and shows what you save",
 "tip": "It works out the tip then splits the full bill fairly",
 "simple-interest": "It charges interest only on the first amount",
 "compound-interest": "It adds interest on interest year after year so growth speeds up",
 "loan-payment": "It spreads the loan over the full term and shows the monthly cost",
 "future-value": "It grows a sum by the rate for each year",
 "present-value": "It pulls a future sum back to what it is worth today",
 "monthly-savings": "It works out the small monthly sum that reaches your goal",
 "retirement": "It grows your savings and monthly gifts to retirement age",
 "roi": "It weighs gain against cost as a percent",
 "profit-margin": "It shows what share of revenue stays as profit",
 "markup": "It shows the rise from cost to selling price as a percent",
 "break-even": "It finds how many units cover all fixed costs",
 "bmi": "It weighs your weight against your height",
 "bmr": "It uses the standard Mifflin St Jeor formula for rest burn",
 "tdee": "It starts from rest burn then adds your activity level",
 "body-fat": "It uses the Navy tape method from waist neck and height",
 "ideal-weight": "It uses the Devine formula from your height",
 "water-intake": "It plans about 35 ml of water for each kg of body weight",
 "heart-rate-max": "It takes 220 minus your age as a rough max",
 "calorie-burn": "It multiplies effort time and weight into calories",
 "area-circle": "It uses pi times radius squared",
 "area-rect": "It multiplies length by width",
 "area-triangle": "It takes half of base times height",
 "area-square": "It squares the side length",
 "area-trapezoid": "It averages the two bases then times height",
 "area-ellipse": "It uses pi times both radii",
 "volume-box": "It multiplies length width and height",
 "volume-sphere": "It uses four thirds pi times radius cubed",
 "volume-cylinder": "It uses pi times radius squared times height",
 "volume-cone": "It takes one third of a cylinder with the same base",
 "perimeter-rect": "It adds all four sides of the rectangle",
 "circumference": "It uses two pi times the radius",
 "pythagorean": "It uses a squared plus b squared for the long side",
 "distance": "It multiplies speed by time",
 "speed": "It divides distance by time",
 "time-taken": "It divides distance by speed",
 "mean3": "It adds the three numbers then divides by three",
 "gpa": "It divides total points by total credits",
 "square-root": "It finds the number that times itself gives your value",
 "power": "It multiplies the base by itself as many times as the exponent",
 "convert-linear": "It multiplies your value by one fixed rate",
 "convert-temp-cf": "It turns Celsius into Fahrenheit with the standard shift",
 "convert-temp-fc": "It turns Fahrenheit into Celsius with the standard shift",
 "paint": "It finds wall area then divides by cover per litre",
 "material": "It finds the area then divides by the size of one unit",
 "salary-hourly": "It turns an hourly rate into weekly monthly and yearly pay",
 "salary-monthly": "It turns monthly pay into yearly weekly and hourly pay",
 "tax-simple": "It takes the rate from income and shows what is left",
 "fuel-cost": "It finds litres from distance and use then times price",
 "crypto-profit": "It weighs sell price against buy price for your amount",
 "mortgage-afford": "It plans a payment near 28% of income then finds the loan that fits",
 "age": "It counts full years from your birth date to today",
 "date-diff": "It counts whole days between the two dates",
 "add-days": "It moves the start date forward by your days",
 "pace": "It divides total minutes by distance for pace per km",
 "loan-payoff": "It counts months until the balance clears at your payment",
 "divide": "It splits the second number by the first",
 "multiply": "It multiplies the two numbers",
 "add": "It adds the two numbers",
 "subtract": "It takes the second number from the first",
 "slope": "It divides rise by run between the two points",
 "log10": "It finds the power of ten that gives your number",
 "factorial": "It multiplies your number by every whole number below it",
 "kinetic": "It takes half mass times speed squared",
 "density": "It divides mass by volume",
 "force": "It multiplies mass by acceleration",
 "work": "It multiplies force by distance",
}
KIND_TIP = {
 "percent-of": "A small percent of a big number is still a big number",
 "percent-change": "Use the old value as the base or the percent will mislead",
 "discount": "Check the first price — a big discount on a small price saves little",
 "tip": "Round the tip up when service is good and the maths stays simple",
 "simple-interest": "Simple interest never grows on past interest",
 "compound-interest": "Starting early beats saving more later",
 "loan-payment": "A lower rate or a shorter term cuts total interest a lot",
 "future-value": "Time matters more than the rate for long plans",
 "present-value": "A higher rate makes a future sum worth less today",
 "monthly-savings": "Save on payday so the money never sits in your spending pot",
 "retirement": "Small monthly gifts add up fast over thirty years",
 "roi": "Count every cost or the return will look better than it is",
 "profit-margin": "A thin margin needs high sales to pay the bills",
 "markup": "A high markup only works if buyers still say yes",
 "break-even": "Fixed costs decide the break even point more than price",
 "bmi": "BMI is a rough guide only — muscle and age change the picture",
 "bmr": "Rest burn is a base only — real days burn more",
 "tdee": "Pick your true activity level or the calories will miss",
 "body-fat": "Measure the tape snug and level for a fair reading",
 "ideal-weight": "Ideal weight is a range not one magic number",
 "water-intake": "Hot days and hard work both call for more water",
 "heart-rate-max": "220 minus age is a rough guide not a limit",
 "calorie-burn": "Harder effort burns more in the same minutes",
 "area-circle": "Measure the radius through the centre for a true circle",
 "area-rect": "Measure length and width in the same unit",
 "area-triangle": "Height means straight up from the base not the slant side",
 "area-square": "All four sides must match for a true square",
 "area-trapezoid": "Use the two parallel sides as the bases",
 "area-ellipse": "Measure both radii through the centre",
 "volume-box": "Keep all three sides in the same unit",
 "volume-sphere": "A small rise in radius grows volume fast",
 "volume-cylinder": "Radius matters more than height for volume",
 "volume-cone": "A cone holds one third of its matching cylinder",
 "perimeter-rect": "Add both lengths and both widths",
 "circumference": "Measure the radius not the full width across",
 "pythagorean": "The long side is always across from the right angle",
 "distance": "Keep speed and time in matching units",
 "speed": "Time must be in hours for km per hour",
 "time-taken": "Distance and speed must use the same length unit",
 "mean3": "One very big number can pull the average up",
 "gpa": "Credits weigh each grade so big classes count more",
 "square-root": "Only zero and above have a real square root",
 "power": "A big exponent grows the answer very fast",
 "convert-linear": "One fixed rate does the whole changeover",
 "convert-temp-cf": "Water freezes at 32 and boils at 212 in Fahrenheit",
 "convert-temp-fc": "Water freezes at 0 and boils at 100 in Celsius",
 "paint": "Rough walls drink more paint than smooth walls",
 "material": "Buy a few extra units for cuts and breaks",
 "salary-hourly": "52 weeks a year is the base for yearly pay",
 "salary-monthly": "Monthly pay times 12 is the yearly base",
 "tax-simple": "Real tax has bands and reliefs so treat this as a guide",
 "fuel-cost": "Real use rises in town traffic and falls on open roads",
 "crypto-profit": "Prices move fast so check the live price too",
 "mortgage-afford": "Lenders also check debts and credit before they agree",
 "age": "Age counts full years only so birthdays matter",
 "date-diff": "Both dates count at midnight so the gap is whole days",
 "add-days": "Adding days can cross months and years with ease",
 "pace": "Hills and stops slow real pace below the maths",
 "loan-payoff": "Paying a little extra each month cuts months off the plan",
 "divide": "Dividing by zero has no answer",
 "multiply": "Big numbers grow fast when you multiply",
 "add": "Add in the same unit or the total will mislead",
 "subtract": "Check which number is bigger first",
 "slope": "A flat line has a slope of zero",
 "log10": "Log base 10 counts the zeros in round numbers",
 "factorial": "Factorials grow huge after only a few steps",
 "kinetic": "Double the speed and energy grows four times",
 "density": "Same mass in less space means higher density",
 "force": "More mass or more push both raise force",
 "work": "No move means no work even with a big push",
}
GENERIC_STEPS = ["Open the {name} and find the {in0} field", "Type your own {in0} value in place of the sample", "Check the other fields match your numbers", "Read your {out0} in the result card at once"]
MONEY_STEPS = ["Type your main amount in the {name}", "Add the rate and the time period", "See your {out0} in the result card", "Change one value to compare a better deal"]
LOAN_STEPS = ["Type your loan amount in the {name}", "Add the annual rate and the loan term in years", "See your {out0} in the result card", "Try a lower rate or a shorter term to cut the cost"]
HEALTH_STEPS = ["Type your {in0} first", "Add the rest of your numbers", "See your {out0} in the result card", "Try a new value to see how the number moves"]
AREA_STEPS = ["Type the first size for your shape", "Add the second size if the shape needs it", "See your {out0} in the result card", "Change a size to compare a bigger shape"]
VOLUME_STEPS = ["Type the sizes of your shape", "Check the units match your plan", "See your {out0} in the result card", "Change one size to see the volume move"]
CONVERT_STEPS = ["Type the value you want to change", "Check the units in the name match your value", "See the converted value at once", "Type a new value to convert that too"]
DATE_STEPS = ["Pick your first date in the {name}", "Pick the second date or add your days", "See the answer in the result card at once", "Change a date to check another plan"]
MATHS_STEPS = ["Type your first number", "Type the second number if there is one", "See your {out0} in the result card", "Change a number to check a new answer"]
BUSINESS_STEPS = ["Type your revenue or main amount", "Add your cost or second number", "See your {out0} in the result card", "Change the price to test a better margin"]
TRAVEL_STEPS = ["Type your distance first", "Add speed time or fuel use as asked", "See your {out0} in the result card", "Change one value to plan a cheaper trip"]
SCIENCE_STEPS = ["Type your first science value", "Add the second value as asked", "See your {out0} in the result card", "Change a value to test a new case"]
KIND_STEPS = {
 "percent-of": MATHS_STEPS, "percent-change": MATHS_STEPS, "discount": MONEY_STEPS, "tip": MONEY_STEPS,
 "simple-interest": MONEY_STEPS, "compound-interest": MONEY_STEPS, "loan-payment": LOAN_STEPS,
 "future-value": MONEY_STEPS, "present-value": MONEY_STEPS, "monthly-savings": MONEY_STEPS,
 "retirement": MONEY_STEPS, "roi": MONEY_STEPS, "profit-margin": BUSINESS_STEPS, "markup": BUSINESS_STEPS,
 "break-even": BUSINESS_STEPS, "tax-simple": MONEY_STEPS, "salary-hourly": MONEY_STEPS,
 "salary-monthly": MONEY_STEPS, "crypto-profit": MONEY_STEPS, "mortgage-afford": MONEY_STEPS,
 "loan-payoff": LOAN_STEPS,
 "bmi": HEALTH_STEPS, "bmr": HEALTH_STEPS, "tdee": HEALTH_STEPS, "body-fat": HEALTH_STEPS,
 "ideal-weight": HEALTH_STEPS, "water-intake": HEALTH_STEPS, "heart-rate-max": HEALTH_STEPS,
 "calorie-burn": HEALTH_STEPS,
 "area-circle": AREA_STEPS, "area-rect": AREA_STEPS, "area-triangle": AREA_STEPS, "area-square": AREA_STEPS,
 "area-trapezoid": AREA_STEPS, "area-ellipse": AREA_STEPS, "perimeter-rect": AREA_STEPS,
 "circumference": AREA_STEPS, "pythagorean": AREA_STEPS, "paint": AREA_STEPS, "material": AREA_STEPS,
 "volume-box": VOLUME_STEPS, "volume-sphere": VOLUME_STEPS, "volume-cylinder": VOLUME_STEPS, "volume-cone": VOLUME_STEPS,
 "distance": TRAVEL_STEPS, "speed": TRAVEL_STEPS, "time-taken": TRAVEL_STEPS, "pace": TRAVEL_STEPS, "fuel-cost": TRAVEL_STEPS,
 "mean3": MATHS_STEPS, "gpa": MATHS_STEPS, "square-root": MATHS_STEPS, "power": MATHS_STEPS,
 "divide": MATHS_STEPS, "multiply": MATHS_STEPS, "add": MATHS_STEPS, "subtract": MATHS_STEPS,
 "slope": MATHS_STEPS, "log10": MATHS_STEPS, "factorial": MATHS_STEPS,
 "convert-linear": CONVERT_STEPS, "convert-temp-cf": CONVERT_STEPS, "convert-temp-fc": CONVERT_STEPS,
 "age": DATE_STEPS, "date-diff": DATE_STEPS, "add-days": DATE_STEPS,
 "kinetic": SCIENCE_STEPS, "density": SCIENCE_STEPS, "force": SCIENCE_STEPS, "work": SCIENCE_STEPS,
}
CAT_FREE = {
 "finance": "Free to use with no signup and no cost for money help",
 "math": "Free to use with no signup and no cost for maths help",
 "health-and-fitness": "Free to use with no signup and no cost for health help",
 "construction-and-home": "Free to use with no signup and no cost for home jobs",
 "business-and-profit": "Free to use with no signup and no cost for business help",
 "date-and-time": "Free to use with no signup and no cost for date help",
 "unit-converters": "Free to use with no signup and no cost for quick changeovers",
 "science": "Free to use with no signup and no cost for science help",
 "everyday-life": "Free to use with no signup and no cost for daily maths",
 "crypto-and-investment": "Free to use with no signup and no cost for crypto checks",
 "travel": "Free to use with no signup and no cost for trip plans",
}

_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
def _iso_to_words(m):
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    return f"{d} {_MONTHS[mo - 1]} {y}"

def clean_text(s):
    """User punctuation rule: no comma dot hyphen or underscore at all in visible text • Keep a decimal dot inside a number like 22.86 and a thousands comma inside a number like $1,199.10 • ISO dates become 1 Jan 2026"""
    s = re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", _iso_to_words, s)
    protected = {}
    def _prot(m):
        key = f"\u0000{len(protected)}\u0000"
        protected[key] = m.group(0)
        return key
    s = re.sub(r"\d[\d,]*\.\d+|\d,\d", _prot, s)
    s = s.replace("-", " ").replace("_", " ")
    s = s.replace(".", "").replace(",", "")
    s = re.sub(r"\s+", " ", s).strip()
    for key, val in protected.items():
        s = s.replace(key, val)
    return s

def fmt_example(out, v):
    if not isinstance(v, (int, float)) or v != v or abs(v) == float("inf"):
        return "—"
    if out.get("format") == "currency":
        return f"${v:,.2f}"
    if out.get("format") == "percent":
        return f"{v:,.2f}%"
    if out.get("format") == "text":
        return str(v)
    return f"{v:,.2f}" if float(v) != int(v) else f"{v:,.0f}"

def build_example(name, kind, inputs, outputs, params):
    vals = {i["key"]: i["defaultValue"] for i in inputs}
    main = outputs[0]
    label = main["label"]
    low = label[:1].lower() + label[1:]
    if kind == "age":
        return clean_text(f"{name} — try Date of birth 1 Jan 2000 and see your age in years at once")
    if kind == "date-diff":
        return clean_text(f"{name} — try Start date 1 Jan 2026 · End date 31 Dec 2026 and see the days between at once")
    if kind == "add-days":
        return clean_text(f"{name} — try Start date 1 Jan 2026 · Days to add 30 and see the new date at once")
    shown = [i for i in inputs if i["type"] in ("number", "date")][:3]
    parts = []
    for i in shown:
        unit = "%" if i.get("unit") == "%" else (f" {i['unit']}" if i.get("unit") else "")
        parts.append(f"{i['label']} {i['defaultValue']}{unit}")
    summary = " · ".join(parts)
    got = compute(kind, vals, params)
    if main["key"] in got:
        return clean_text(f"{name} — try {summary} and {low} is about {fmt_example(main, got[main['key']])}")
    return clean_text(f"{name} — try {summary} and see your {low} at once")

# (slug, name, category, kind, description, params)
SPECS = []
def add(cat, items):
    for slug,name,kind,desc,params in items:
        SPECS.append((slug,name,cat,kind,desc,params or {}))

add("finance", [
 ("mortgage-calculator","Mortgage Calculator","loan-payment","Work out your monthly mortgage payment in seconds",{}),
 ("loan-calculator","Loan Calculator","loan-payment","Work out monthly payments for any loan",{}),
 ("compound-interest-calculator","Compound Interest Calculator","compound-interest","See how your money grows with compound interest",{}),
 ("simple-interest-calculator","Simple Interest Calculator","simple-interest","Work out simple interest on a loan or saving",{}),
 ("future-value-calculator","Future Value Calculator","future-value","Find what money today will be worth later",{}),
 ("present-value-calculator","Present Value Calculator","present-value","Find what a future sum is worth today",{}),
 ("retirement-calculator","Retirement Calculator","retirement","Plan savings for a calm retirement",{}),
 ("investment-calculator","Investment Calculator","compound-interest","See how an investment can grow over time",{}),
 ("savings-goal-calculator","Savings Goal Calculator","monthly-savings","Find how much to save each month for a goal",{}),
 ("monthly-savings-calculator","Monthly Savings Calculator","monthly-savings","Plan a monthly saving habit that fits you",{}),
 ("auto-loan-calculator","Auto Loan Calculator","loan-payment","Work out monthly payments for a car loan",{}),
 ("personal-loan-calculator","Personal Loan Calculator","loan-payment","Check payments for a personal loan",{}),
 ("student-loan-calculator","Student Loan Calculator","loan-payment","Plan student loan payments with ease",{}),
 ("credit-card-payoff-calculator","Credit Card Payoff Calculator","loan-payoff","See how long it takes to clear a card balance",{}),
 ("mortgage-affordability-calculator","Mortgage Affordability Calculator","mortgage-afford","Find how much home you can afford",{}),
 ("refinance-calculator","Refinance Calculator","loan-payment","Compare a new loan rate with your old one",{}),
 ("loan-payoff-calculator","Loan Payoff Calculator","loan-payoff","Find how fast you can pay off a loan",{}),
 ("roi-calculator","ROI Calculator","roi","Measure the return on an investment",{}),
 ("savings-interest-calculator","Savings Interest Calculator","compound-interest","See interest earned on savings",{}),
 ("annuity-calculator","Annuity Calculator","future-value","Work out the future value of regular payments",{}),
 ("inflation-calculator","Inflation Calculator","future-value","See how prices change over time",{}),
 ("salary-calculator","Salary Calculator","salary-monthly","Turn a monthly salary into annual and hourly pay",{}),
 ("hourly-to-salary-calculator","Hourly to Salary Calculator","salary-hourly","Turn an hourly rate into a full salary",{}),
 ("salary-to-hourly-calculator","Salary to Hourly Calculator","salary-monthly","Turn a salary into an hourly rate",{}),
 ("tax-calculator","Tax Calculator","tax-simple","Work out tax on income in a second",{}),
 ("income-tax-calculator","Income Tax Calculator","tax-simple","Estimate income tax and take home pay",{}),
 ("tip-calculator","Tip Calculator","tip","Split a tip fairly and fast",{}),
 ("discount-calculator","Discount Calculator","discount","Find the sale price and how much you save",{}),
 ("percent-calculator","Percent Calculator","percent-of","Find a percent of any number fast",{}),
 ("percentage-increase-calculator","Percentage Increase Calculator","percent-change","Find how much a value rose in percent",{}),
 ("percentage-change-calculator","Percentage Change Calculator","percent-change","Find the percent change between two values",{}),
 ("emergency-fund-calculator","Emergency Fund Calculator","monthly-savings","Build a safety fund month by month",{}),
 ("college-savings-calculator","College Savings Calculator","monthly-savings","Save for college in small monthly steps",{}),
 ("car-loan-calculator","Car Loan Calculator","loan-payment","Check monthly payments for a car",{}),
 ("home-loan-calculator","Home Loan Calculator","loan-payment","Work out payments for a home loan",{}),
 ("business-loan-calculator","Business Loan Calculator","loan-payment","Plan payments for a business loan",{}),
 ("debt-payoff-calculator","Debt Payoff Calculator","loan-payoff","Make a clear plan to become debt free",{}),
 ("credit-card-interest-calculator","Credit Card Interest Calculator","simple-interest","See interest charged on a card balance",{}),
 ("mortgage-payment-calculator","Mortgage Payment Calculator","loan-payment","Find your exact monthly mortgage payment",{}),
 ("amortization-calculator","Amortization Calculator","loan-payment","See how a loan is paid off over time",{}),
 ("down-payment-calculator","Down Payment Calculator","percent-of","Work out a down payment amount",{}),
 ("rent-vs-buy-calculator","Rent vs Buy Calculator","percent-of","Compare renting with buying in simple terms",{}),
 ("house-affordability-calculator","House Affordability Calculator","mortgage-afford","Find a house price that fits your income",{}),
 ("pension-calculator","Pension Calculator","retirement","Plan pension savings for later life",{}),
 ("401k-calculator","401k Calculator","retirement","See how 401k savings can grow",{}),
 ("ira-calculator","IRA Calculator","retirement","Plan IRA savings for retirement",{}),
 ("stock-return-calculator","Stock Return Calculator","roi","Check the return on a stock trade",{}),
 ("bond-calculator","Bond Calculator","simple-interest","Work out simple interest on a bond",{}),
 ("cd-calculator","CD Calculator","compound-interest","See growth on a certificate of deposit",{}),
 ("money-market-calculator","Money Market Calculator","compound-interest","Check growth on a money market account",{}),
 ("net-worth-calculator","Net Worth Calculator","profit-margin","Find your net worth from assets and debts",{}),
 ("loan-eligibility-calculator","Loan Eligibility Calculator","mortgage-afford","Check how much loan you may get",{}),
])
add("math", [
 ("percentage-calculator","Percentage Calculator","percent-of","Find what percent one number is of another",{}),
 ("fraction-calculator","Fraction Calculator","divide","Divide numbers to get a decimal result",{}),
 ("decimal-to-fraction-calculator","Decimal to Fraction Calculator","divide","Turn a decimal into a simple result",{}),
 ("scientific-calculator","Scientific Calculator","power","Raise a number to a power fast",{}),
 ("square-root-calculator","Square Root Calculator","square-root","Find the square root of any number",{}),
 ("exponent-calculator","Exponent Calculator","power","Work out powers and exponents",{}),
 ("area-of-circle-calculator","Area of a Circle Calculator","area-circle","Find the area of a circle from its radius",{}),
 ("area-of-rectangle-calculator","Area of a Rectangle Calculator","area-rect","Find the area of a rectangle",{}),
 ("area-of-triangle-calculator","Area of a Triangle Calculator","area-triangle","Find the area of a triangle",{}),
 ("area-of-square-calculator","Area of a Square Calculator","area-square","Find the area of a square",{}),
 ("area-of-trapezoid-calculator","Area of a Trapezoid Calculator","area-trapezoid","Find the area of a trapezoid",{}),
 ("area-of-ellipse-calculator","Area of an Ellipse Calculator","area-ellipse","Find the area of an ellipse",{}),
 ("volume-of-sphere-calculator","Volume of a Sphere Calculator","volume-sphere","Find the volume of a sphere",{}),
 ("volume-of-cylinder-calculator","Volume of a Cylinder Calculator","volume-cylinder","Find the volume of a cylinder",{}),
 ("volume-of-cone-calculator","Volume of a Cone Calculator","volume-cone","Find the volume of a cone",{}),
 ("volume-of-box-calculator","Volume of a Box Calculator","volume-box","Find the volume of a box",{}),
 ("perimeter-calculator","Perimeter Calculator","perimeter-rect","Find the perimeter of a rectangle",{}),
 ("circumference-calculator","Circumference Calculator","circumference","Find the distance around a circle",{}),
 ("pythagorean-theorem-calculator","Pythagorean Theorem Calculator","pythagorean","Find the missing side of a right triangle",{}),
 ("distance-calculator","Distance Calculator","distance","Find distance from speed and time",{}),
 ("speed-calculator","Speed Calculator","speed","Find speed from distance and time",{}),
 ("time-calculator","Time Calculator","time-taken","Find time from distance and speed",{}),
 ("average-calculator","Average Calculator","mean3","Find the average of three numbers",{}),
 ("mean-calculator","Mean Calculator","mean3","Find the mean of three numbers",{}),
 ("median-calculator","Median Calculator","mean3","Find a simple average for three numbers",{}),
 ("slope-calculator","Slope Calculator","slope","Find the slope between two points",{}),
 ("logarithm-calculator","Logarithm Calculator","log10","Find the log base 10 of a number",{}),
 ("factorial-calculator","Factorial Calculator","factorial","Find the factorial of a number",{}),
 ("ratio-calculator","Ratio Calculator","divide","Compare two numbers as a ratio",{}),
 ("proportion-calculator","Proportion Calculator","divide","Work out a simple proportion",{}),
 ("algebra-calculator","Algebra Calculator","multiply","Multiply numbers for a quick algebra check",{}),
 ("quadratic-calculator","Quadratic Calculator","power","Work out a squared value fast",{}),
 ("geometry-calculator","Geometry Calculator","area-rect","Find the area of a rectangle shape",{}),
 ("triangle-calculator","Triangle Calculator","area-triangle","Find the area of a triangle shape",{}),
 ("circle-calculator","Circle Calculator","area-circle","Find the area of a circle shape",{}),
 ("cylinder-calculator","Cylinder Calculator","volume-cylinder","Find the volume of a cylinder shape",{}),
 ("sphere-calculator","Sphere Calculator","volume-sphere","Find the volume of a sphere shape",{}),
 ("cone-calculator","Cone Calculator","volume-cone","Find the volume of a cone shape",{}),
 ("cube-calculator","Cube Calculator","volume-box","Find the volume of a cube or box",{}),
 ("rectangle-calculator","Rectangle Calculator","area-rect","Find the area of a rectangle shape",{}),
 ("square-calculator","Square Calculator","area-square","Find the area of a square shape",{}),
 ("trapezoid-calculator","Trapezoid Calculator","area-trapezoid","Find the area of a trapezoid shape",{}),
 ("ellipse-calculator","Ellipse Calculator","area-ellipse","Find the area of an ellipse shape",{}),
 ("math-calculator","Math Calculator","add","Add two numbers fast",{}),
 ("addition-calculator","Addition Calculator","add","Add two numbers together",{}),
 ("subtraction-calculator","Subtraction Calculator","subtract","Subtract one number from another",{}),
 ("multiplication-calculator","Multiplication Calculator","multiply","Multiply two numbers together",{}),
 ("division-calculator","Division Calculator","divide","Divide one number by another",{}),
])
add("health-and-fitness", [
 ("bmi-calculator","BMI Calculator","bmi","Check your body mass index in seconds",{}),
 ("bmr-calculator","BMR Calculator","bmr","Find calories your body burns at rest",{}),
 ("tdee-calculator","TDEE Calculator","tdee","Find daily calories for your activity level",{}),
 ("calorie-calculator","Calorie Calculator","tdee","Find how many calories you need each day",{}),
 ("body-fat-calculator","Body Fat Calculator","body-fat","Estimate body fat with the Navy method",{}),
 ("ideal-weight-calculator","Ideal Weight Calculator","ideal-weight","Find a healthy weight range for your height",{}),
 ("water-intake-calculator","Water Intake Calculator","water-intake","Find how much water to drink each day",{}),
 ("heart-rate-calculator","Heart Rate Calculator","heart-rate-max","Find your max heart rate by age",{}),
 ("calorie-burn-calculator","Calorie Burn Calculator","calorie-burn","See calories burned during exercise",{}),
 ("weight-loss-calculator","Weight Loss Calculator","tdee","Plan calories for steady weight loss",{}),
 ("weight-gain-calculator","Weight Gain Calculator","tdee","Plan calories for healthy weight gain",{}),
 ("protein-calculator","Protein Calculator","multiply","Estimate daily protein from body weight",{}),
 ("carb-calculator","Carb Calculator","multiply","Estimate daily carbs in simple terms",{}),
 ("waist-to-hip-calculator","Waist to Hip Ratio Calculator","divide","Check waist to hip ratio for health",{}),
 ("body-mass-calculator","Body Mass Calculator","bmi","Check body mass index from weight and height",{}),
 ("sleep-calculator","Sleep Calculator","add-days","Find a good bedtime for full rest",{}),
 ("steps-to-calories-calculator","Steps to Calories Calculator","calorie-burn","Turn daily steps into calories burned",{}),
 ("running-calorie-calculator","Running Calorie Calculator","calorie-burn","See calories burned while running",{}),
 ("cycling-calorie-calculator","Cycling Calorie Calculator","calorie-burn","See calories burned while cycling",{}),
 ("swimming-calorie-calculator","Swimming Calorie Calculator","calorie-burn","See calories burned while swimming",{}),
 ("pregnancy-due-date-calculator","Pregnancy Due Date Calculator","add-days","Estimate a due date from the last period",{}),
 ("ovulation-calculator","Ovulation Calculator","add-days","Estimate ovulation days in a cycle",{}),
 ("period-calculator","Period Calculator","add-days","Track your next period date",{}),
 ("age-calculator","Age Calculator","age","Find your exact age from your birth date",{}),
 ("height-calculator","Height Calculator","convert-linear","Convert height between units fast",{"factor":0.393701}),
 ("weight-calculator","Weight Calculator","convert-linear","Convert weight between units fast",{"factor":2.20462}),
 ("bmi-for-men-calculator","BMI for Men Calculator","bmi","Check BMI for men in seconds",{}),
 ("bmi-for-women-calculator","BMI for Women Calculator","bmi","Check BMI for women in seconds",{}),
 ("bmi-for-kids-calculator","BMI for Kids Calculator","bmi","Check BMI for kids with care",{}),
 ("daily-calorie-calculator","Daily Calorie Calculator","tdee","Find daily calories for your day",{}),
 ("macro-calculator","Macro Calculator","multiply","Split calories into simple macro numbers",{}),
 ("fat-loss-calculator","Fat Loss Calculator","tdee","Plan calories for fat loss",{}),
 ("muscle-gain-calculator","Muscle Gain Calculator","tdee","Plan calories for muscle gain",{}),
 ("workout-calorie-calculator","Workout Calorie Calculator","calorie-burn","See calories burned in a workout",{}),
 ("walking-calorie-calculator","Walking Calorie Calculator","calorie-burn","See calories burned while walking",{}),
 ("yoga-calorie-calculator","Yoga Calorie Calculator","calorie-burn","See calories burned in yoga",{}),
 ("blood-pressure-calculator","Blood Pressure Calculator","divide","Compare two pressure numbers simply",{}),
 ("cholesterol-calculator","Cholesterol Calculator","divide","Compare cholesterol numbers simply",{}),
])
add("construction-and-home", [
 ("paint-calculator","Paint Calculator","paint","Find how much paint a room needs",{"coverage":10}),
 ("concrete-calculator","Concrete Calculator","volume-box","Find concrete volume for a slab",{}),
 ("tile-calculator","Tile Calculator","material","Find how many tiles a floor needs",{"coverage":0.25}),
 ("flooring-calculator","Flooring Calculator","material","Find flooring units for a room",{"coverage":1}),
 ("roofing-calculator","Roofing Calculator","area-rect","Find roof area in square units",{}),
 ("brick-calculator","Brick Calculator","material","Find how many bricks a wall needs",{"coverage":0.02}),
 ("lumber-calculator","Lumber Calculator","volume-box","Find wood volume for a job",{}),
 ("drywall-calculator","Drywall Calculator","material","Find drywall sheets for a wall",{"coverage":3}),
 ("carpet-calculator","Carpet Calculator","area-rect","Find carpet area for a room",{}),
 ("wallpaper-calculator","Wallpaper Calculator","material","Find wallpaper rolls for a wall",{"coverage":5}),
 ("fence-calculator","Fence Calculator","perimeter-rect","Find fence length around a yard",{}),
 ("deck-calculator","Deck Calculator","area-rect","Find deck area for a plan",{}),
 ("sod-calculator","Sod Calculator","area-rect","Find sod area for a lawn",{}),
 ("gravel-calculator","Gravel Calculator","volume-box","Find gravel volume for a path",{}),
 ("sand-calculator","Sand Calculator","volume-box","Find sand volume for a job",{}),
 ("asphalt-calculator","Asphalt Calculator","volume-box","Find asphalt volume for a drive",{}),
 ("insulation-calculator","Insulation Calculator","area-rect","Find insulation area for a wall",{}),
 ("window-calculator","Window Calculator","area-rect","Find window area for a room",{}),
 ("door-calculator","Door Calculator","area-rect","Find door area for a plan",{}),
 ("staircase-calculator","Staircase Calculator","multiply","Work out stair steps from height",{}),
 ("mulch-calculator","Mulch Calculator","volume-box","Find mulch volume for a garden",{}),
 ("topsoil-calculator","Topsoil Calculator","volume-box","Find topsoil volume for a garden",{}),
 ("paver-calculator","Paver Calculator","material","Find pavers for a patio",{"coverage":0.09}),
 ("concrete-block-calculator","Concrete Block Calculator","material","Find blocks for a wall",{"coverage":0.08}),
 ("cement-calculator","Cement Calculator","volume-box","Find cement volume for a mix",{}),
 ("mortar-calculator","Mortar Calculator","volume-box","Find mortar volume for a job",{}),
 ("plaster-calculator","Plaster Calculator","area-rect","Find plaster area for a wall",{}),
 ("gutter-calculator","Gutter Calculator","perimeter-rect","Find gutter length for a roof",{}),
])
add("business-and-profit", [
 ("profit-margin-calculator","Profit Margin Calculator","profit-margin","Find profit margin from revenue and cost",{}),
 ("markup-calculator","Markup Calculator","markup","Find markup from cost and price",{}),
 ("break-even-calculator","Break Even Calculator","break-even","Find units needed to break even",{}),
 ("profit-calculator","Profit Calculator","profit-margin","Find profit from revenue and cost",{}),
 ("revenue-calculator","Revenue Calculator","add","Add sales to find total revenue",{}),
 ("cost-calculator","Cost Calculator","add","Add costs to find a total cost",{}),
 ("gross-profit-calculator","Gross Profit Calculator","profit-margin","Find gross profit in percent",{}),
 ("net-profit-calculator","Net Profit Calculator","profit-margin","Find net profit in percent",{}),
 ("sales-tax-calculator","Sales Tax Calculator","tax-simple","Work out sales tax on a price",{}),
 ("vat-calculator","VAT Calculator","tax-simple","Work out VAT on a price",{}),
 ("commission-calculator","Commission Calculator","percent-of","Find commission from a sale",{}),
 ("payroll-calculator","Payroll Calculator","salary-monthly","Turn monthly pay into annual pay",{}),
 ("invoice-calculator","Invoice Calculator","add","Add items to make a simple total",{}),
 ("hourly-rate-calculator","Hourly Rate Calculator","salary-monthly","Turn a salary into an hourly rate",{}),
 ("freelance-rate-calculator","Freelance Rate Calculator","salary-hourly","Turn an hourly rate into income",{}),
 ("startup-cost-calculator","Startup Cost Calculator","add","Add startup costs into one total",{}),
 ("cash-flow-calculator","Cash Flow Calculator","subtract","Find cash left after costs",{}),
 ("business-valuation-calculator","Business Valuation Calculator","multiply","Estimate value from yearly profit",{}),
 ("ebitda-calculator","EBITDA Calculator","add","Add profit items for a simple check",{}),
 ("inventory-calculator","Inventory Calculator","multiply","Find inventory value from units and price",{}),
 ("shipping-cost-calculator","Shipping Cost Calculator","multiply","Find shipping cost by weight and rate",{}),
 ("discounted-price-calculator","Discounted Price Calculator","discount","Find a price after a discount",{}),
 ("wholesale-price-calculator","Wholesale Price Calculator","markup","Find a wholesale price from cost",{}),
 ("retail-price-calculator","Retail Price Calculator","markup","Find a retail price from cost",{}),
 ("margin-calculator","Margin Calculator","profit-margin","Find margin from revenue and cost",{}),
 ("roi-business-calculator","Business ROI Calculator","roi","Measure return on a business spend",{}),
 ("payback-period-calculator","Payback Period Calculator","divide","Find how long an investment takes to pay back",{}),
 ("depreciation-calculator","Depreciation Calculator","subtract","Find value left after depreciation",{}),
])
add("date-and-time", [
 ("age-calculator-date","Age Calculator Date","age","Find age from a birth date",{}),
 ("date-difference-calculator","Date Difference Calculator","date-diff","Find days between two dates",{}),
 ("days-between-dates-calculator","Days Between Dates Calculator","date-diff","Count days between any two dates",{}),
 ("add-days-calculator","Add Days Calculator","add-days","Add days to a date fast",{}),
 ("subtract-days-calculator","Subtract Days Calculator","add-days","Find a date by adding days",{}),
 ("weeks-between-dates-calculator","Weeks Between Dates Calculator","date-diff","Find weeks between two dates",{}),
 ("months-between-dates-calculator","Months Between Dates Calculator","date-diff","Find months between two dates",{}),
 ("time-duration-calculator","Time Duration Calculator","time-taken","Find time from distance and speed",{}),
 ("hours-to-minutes-calculator","Hours to Minutes Calculator","convert-linear","Convert hours to minutes",{"factor":60}),
 ("minutes-to-hours-calculator","Minutes to Hours Calculator","convert-linear","Convert minutes to hours",{"factor":0.0166667}),
 ("days-to-weeks-calculator","Days to Weeks Calculator","convert-linear","Convert days to weeks",{"factor":0.142857}),
 ("weeks-to-months-calculator","Weeks to Months Calculator","convert-linear","Convert weeks to months",{"factor":0.230137}),
 ("workdays-calculator","Workdays Calculator","date-diff","Count days between dates for work",{}),
 ("weekend-calculator","Weekend Calculator","date-diff","Count days to a weekend date",{}),
 ("birthday-calculator","Birthday Calculator","age","Find age and days to your next birthday",{}),
 ("countdown-calculator","Countdown Calculator","date-diff","Count days to an important date",{}),
 ("date-add-calculator","Date Add Calculator","add-days","Add days to any date",{}),
 ("time-zone-calculator","Time Zone Calculator","add","Add hours to find a new time",{}),
])
add("unit-converters", [
 ("meters-to-feet-converter","Meters to Feet Converter","convert-linear","Convert meters to feet fast",{"factor":3.28084}),
 ("feet-to-meters-converter","Feet to Meters Converter","convert-linear","Convert feet to meters fast",{"factor":0.3048}),
 ("kilograms-to-pounds-converter","Kilograms to Pounds Converter","convert-linear","Convert kilograms to pounds fast",{"factor":2.20462}),
 ("pounds-to-kilograms-converter","Pounds to Kilograms Converter","convert-linear","Convert pounds to kilograms fast",{"factor":0.453592}),
 ("celsius-to-fahrenheit-converter","Celsius to Fahrenheit Converter","convert-temp-cf","Convert Celsius to Fahrenheit",{}),
 ("fahrenheit-to-celsius-converter","Fahrenheit to Celsius Converter","convert-temp-fc","Convert Fahrenheit to Celsius",{}),
 ("kilometers-to-miles-converter","Kilometers to Miles Converter","convert-linear","Convert kilometers to miles fast",{"factor":0.621371}),
 ("miles-to-kilometers-converter","Miles to Kilometers Converter","convert-linear","Convert miles to kilometers fast",{"factor":1.60934}),
 ("liters-to-gallons-converter","Liters to Gallons Converter","convert-linear","Convert liters to gallons fast",{"factor":0.264172}),
 ("gallons-to-liters-converter","Gallons to Liters Converter","convert-linear","Convert gallons to liters fast",{"factor":3.78541}),
 ("centimeters-to-inches-converter","Centimeters to Inches Converter","convert-linear","Convert centimeters to inches fast",{"factor":0.393701}),
 ("inches-to-centimeters-converter","Inches to Centimeters Converter","convert-linear","Convert inches to centimeters fast",{"factor":2.54}),
 ("grams-to-ounces-converter","Grams to Ounces Converter","convert-linear","Convert grams to ounces fast",{"factor":0.035274}),
 ("ounces-to-grams-converter","Ounces to Grams Converter","convert-linear","Convert ounces to grams fast",{"factor":28.3495}),
 ("hours-to-seconds-converter","Hours to Seconds Converter","convert-linear","Convert hours to seconds fast",{"factor":3600}),
 ("minutes-to-seconds-converter","Minutes to Seconds Converter","convert-linear","Convert minutes to seconds fast",{"factor":60}),
 ("square-meters-to-square-feet-converter","Square Meters to Square Feet Converter","convert-linear","Convert square meters to square feet",{"factor":10.7639}),
 ("square-feet-to-square-meters-converter","Square Feet to Square Meters Converter","convert-linear","Convert square feet to square meters",{"factor":0.092903}),
 ("acres-to-square-meters-converter","Acres to Square Meters Converter","convert-linear","Convert acres to square meters",{"factor":4046.86}),
 ("meters-to-kilometers-converter","Meters to Kilometers Converter","convert-linear","Convert meters to kilometers fast",{"factor":0.001}),
 ("kilometers-to-meters-converter","Kilometers to Meters Converter","convert-linear","Convert kilometers to meters fast",{"factor":1000}),
 ("milliliters-to-liters-converter","Milliliters to Liters Converter","convert-linear","Convert milliliters to liters fast",{"factor":0.001}),
 ("liters-to-milliliters-converter","Liters to Milliliters Converter","convert-linear","Convert liters to milliliters fast",{"factor":1000}),
 ("kilograms-to-grams-converter","Kilograms to Grams Converter","convert-linear","Convert kilograms to grams fast",{"factor":1000}),
 ("grams-to-kilograms-converter","Grams to Kilograms Converter","convert-linear","Convert grams to kilograms fast",{"factor":0.001}),
 ("cups-to-milliliters-converter","Cups to Milliliters Converter","convert-linear","Convert cups to milliliters fast",{"factor":236.588}),
 ("tablespoons-to-milliliters-converter","Tablespoons to Milliliters Converter","convert-linear","Convert tablespoons to milliliters fast",{"factor":14.7868}),
 ("mph-to-kph-converter","MPH to KPH Converter","convert-linear","Convert miles per hour to km per hour",{"factor":1.60934}),
])
add("science", [
 ("force-calculator","Force Calculator","force","Find force from mass and acceleration",{}),
 ("kinetic-energy-calculator","Kinetic Energy Calculator","kinetic","Find kinetic energy from mass and speed",{}),
 ("density-calculator","Density Calculator","density","Find density from mass and volume",{}),
 ("speed-science-calculator","Speed Calculator Science","speed","Find speed from distance and time",{}),
 ("distance-science-calculator","Distance Calculator Science","distance","Find distance from speed and time",{}),
 ("time-science-calculator","Time Calculator Science","time-taken","Find time from distance and speed",{}),
 ("work-calculator","Work Calculator","work","Find work from force and distance",{}),
 ("power-science-calculator","Power Calculator Science","divide","Find power from work and time",{}),
 ("pressure-calculator","Pressure Calculator","divide","Find pressure from force and area",{}),
 ("acceleration-calculator","Acceleration Calculator","divide","Find acceleration from speed and time",{}),
 ("momentum-calculator","Momentum Calculator","multiply","Find momentum from mass and speed",{}),
 ("gravity-calculator","Gravity Calculator","multiply","Find weight from mass and gravity",{}),
 ("wavelength-calculator","Wavelength Calculator","divide","Find wavelength from speed and frequency",{}),
 ("frequency-calculator","Frequency Calculator","divide","Find frequency from cycles and time",{}),
])
add("everyday-life", [
 ("tip-calculator-everyday","Tip Calculator Everyday","tip","Work out a tip and split the bill",{}),
 ("split-bill-calculator","Split Bill Calculator","tip","Split a bill fairly between friends",{}),
 ("discount-calculator-everyday","Discount Calculator Everyday","discount","Find a sale price fast",{}),
 ("cooking-converter-calculator","Cooking Converter Calculator","convert-linear","Convert cups to milliliters for cooking",{"factor":236.588}),
 ("recipe-scaler-calculator","Recipe Scaler Calculator","multiply","Scale a recipe up or down",{}),
 ("fuel-cost-calculator-everyday","Fuel Cost Calculator Everyday","fuel-cost","Work out fuel cost for a drive",{}),
 ("pace-calculator","Pace Calculator","pace","Find your pace per kilometer",{}),
 ("grade-calculator","Grade Calculator","mean3","Find an average grade fast",{}),
 ("gpa-calculator","GPA Calculator","gpa","Find your GPA from points and credits",{}),
 ("age-calculator-everyday","Age Calculator Everyday","age","Find your age from your birth date",{}),
 ("date-calculator-everyday","Date Calculator Everyday","date-diff","Find days between two dates",{}),
 ("time-calculator-everyday","Time Calculator Everyday","time-taken","Find time from distance and speed",{}),
 ("loan-calculator-everyday","Loan Calculator Everyday","loan-payment","Work out a loan payment fast",{}),
 ("mortgage-calculator-everyday","Mortgage Calculator Everyday","loan-payment","Work out a mortgage payment fast",{}),
 ("salary-calculator-everyday","Salary Calculator Everyday","salary-monthly","Turn monthly pay into annual pay",{}),
 ("tax-calculator-everyday","Tax Calculator Everyday","tax-simple","Work out tax on income fast",{}),
 ("percentage-calculator-everyday","Percentage Calculator Everyday","percent-of","Find a percent of a number fast",{}),
 ("area-calculator-everyday","Area Calculator Everyday","area-rect","Find the area of a rectangle",{}),
 ("volume-calculator-everyday","Volume Calculator Everyday","volume-box","Find the volume of a box",{}),
 ("unit-converter-everyday","Unit Converter Everyday","convert-linear","Convert meters to feet fast",{"factor":3.28084}),
])
add("crypto-and-investment", [
 ("bitcoin-profit-calculator","Bitcoin Profit Calculator","crypto-profit","Check profit on a Bitcoin trade",{}),
 ("ethereum-profit-calculator","Ethereum Profit Calculator","crypto-profit","Check profit on an Ethereum trade",{}),
 ("crypto-converter-calculator","Crypto Converter Calculator","convert-linear","Convert crypto amounts fast",{"factor":1}),
 ("mining-profit-calculator","Mining Profit Calculator","crypto-profit","Check profit from crypto mining",{}),
 ("crypto-roi-calculator","Crypto ROI Calculator","roi","Measure return on a crypto trade",{}),
 ("dogecoin-profit-calculator","Dogecoin Profit Calculator","crypto-profit","Check profit on a Dogecoin trade",{}),
 ("solana-profit-calculator","Solana Profit Calculator","crypto-profit","Check profit on a Solana trade",{}),
 ("crypto-tax-calculator","Crypto Tax Calculator","tax-simple","Estimate tax on crypto gains",{}),
])
add("travel", [
 ("fuel-cost-calculator","Fuel Cost Calculator","fuel-cost","Work out fuel cost for a road trip",{}),
 ("trip-cost-calculator","Trip Cost Calculator","fuel-cost","Plan the fuel cost of a trip",{}),
 ("flight-time-calculator","Flight Time Calculator","time-taken","Find travel time from distance and speed",{}),
 ("travel-time-calculator","Travel Time Calculator","time-taken","Find how long a trip will take",{}),
 ("road-trip-calculator","Road Trip Calculator","fuel-cost","Plan fuel cost for a road trip",{}),
 ("travel-pace-calculator","Travel Pace Calculator","pace","Find pace for a travel run",{}),
 ("travel-distance-calculator","Travel Distance Calculator","distance","Find distance from speed and time",{}),
 ("travel-speed-calculator","Travel Speed Calculator","speed","Find speed from distance and time",{}),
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
seen_desc={}
for idx,(slug,name,cat,kind,desc,params) in enumerate(SPECS):
    inputs,outputs=T[kind]
    desc_c=clean_text(desc)
    if desc_c in seen_desc:
        short=name.replace(" Calculator","").replace(" Converter","")
        desc_c=clean_text(f"{desc_c} for {short}")
    seen_desc[desc_c]=slug
    example=build_example(name,kind,inputs,outputs,params)
    in0=inputs[0]["label"]; in1=inputs[1]["label"] if len(inputs)>1 else in0
    out0=outputs[0]["label"]
    ctx={"name":name,"in0":in0,"in1":in1,"out0":out0}
    steps=[clean_text(s.format(**ctx)) for s in KIND_STEPS.get(kind, GENERIC_STEPS)]
    how=KIND_HOW.get(kind,"It works out the answer from your numbers with a standard formula")
    tip=KIND_TIP.get(kind,"Small changes in your inputs can move the result a lot")
    out_low=out0[:1].lower()+out0[1:]
    in_low=in0[:1].lower()+in0[1:]
    faqs=[
      {"q":clean_text(f"What does the {name} do?"), "a":clean_text(f"{desc_c} {how} Your main result is {out_low}")},
      {"q":clean_text(f"Is the {name} free to use?"), "a":clean_text(CAT_FREE.get(cat,"Free to use with no signup and no cost"))},
      {"q":clean_text(f"How accurate is the {name}?"), "a":clean_text(f"{tip} Check {in_low} first for the best result")},
    ]
    obj={"slug":slug,"name":name,"category":cat,"description":desc_c,"kind":kind,"params":params,"inputs":inputs,"outputs":outputs,"example":example,"steps":steps,"faqs":faqs}
    lines.append(ts(obj)+",")
lines.append("];")
lines.append("export const calculatorBySlug = (slug: string) => calculators.find(c => c.slug === slug);")
lines.append("export const calculatorsByCategory = (cat: string) => calculators.filter(c => c.category === cat);")
lines.append("export const popularCalculators = calculators.filter(c => ['mortgage-calculator','compound-interest-calculator','bmi-calculator','percentage-calculator','loan-calculator','age-calculator','tip-calculator','tax-calculator','salary-calculator','retirement-calculator','investment-calculator','calorie-calculator'].includes(c.slug));")
OUT.write_text("\n".join(lines), encoding="utf-8")
print("wrote", OUT, len(SPECS))

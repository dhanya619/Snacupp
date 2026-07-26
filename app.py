import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# DATABASE SETUP

conn = sqlite3.connect("database.db", check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS users(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    password TEXT,

    phone TEXT,

    age INTEGER

)

""")

conn.commit()

# SNACK DATA

snacks = [

{
    "id":0,
    "name":"Fruit Yogurt Bowl",
    "recommended":"Junior",

    "protein":20,
    "fiber":25,
    "carbs":35,
    "fats":10,
    "vitamins":10,

    "benefits":[
        "Boosts immunity 🍊",
        "Good for digestion 🌿",
        "Provides natural energy ⚡"
    ],

    "ingredients":[
        "🥛 Greek Yogurt",
        "🍓 Strawberries",
        "🍌 Banana",
        "🍯 Honey"
    ],

    "steps":[
        "1️⃣ Add yogurt into bowl",
        "2️⃣ Slice fruits carefully",
        "3️⃣ Add fruits into yogurt",
        "4️⃣ Pour honey gently 🍯",
        "5️⃣ Serve chilled ✨"
    ],

    "image":"https://images.unsplash.com/photo-1488477181946-6428a0291777"
},

{
    "id":1,
    "name":"Mini Pancake Stack",
    "recommended":"Junior",

    "protein":15,
    "fiber":10,
    "carbs":50,
    "fats":15,
    "vitamins":10,

    "benefits":[
        "Fun breakfast for kids 🥞",
        "Provides energy ⚡",
        "Rich in calcium 🥛"
    ],

    "ingredients":[
        "🥞 Pancake mix",
        "🥛 Milk",
        "🍯 Maple syrup",
        "🍓 Berries"
    ],

    "steps":[
        "1️⃣ Prepare pancake batter",
        "2️⃣ Cook mini pancakes",
        "3️⃣ Stack pancakes carefully",
        "4️⃣ Add berries on top 🍓",
        "5️⃣ Pour syrup and enjoy ✨"
    ],

    "image":"https://images.unsplash.com/photo-1528207776546-365bb710ee93"
},

{
    "id":2,
    "name":"Chocolate Banana Smoothie",
    "recommended":"Junior",

    "protein":18,
    "fiber":15,
    "carbs":40,
    "fats":12,
    "vitamins":15,

    "benefits":[
        "Improves mood 😊",
        "Provides healthy energy ⚡",
        "Rich in potassium 🍌"
    ],

    "ingredients":[
        "🍌 Banana",
        "🥛 Milk",
        "🍫 Cocoa powder",
        "🧊 Ice cubes"
    ],

    "steps":[
        "1️⃣ Add ingredients into blender",
        "2️⃣ Blend until smooth",
        "3️⃣ Pour into glass",
        "4️⃣ Add banana slices 🍌",
        "5️⃣ Serve cold ✨"
    ],

    "image":"https://images.unsplash.com/photo-1577805947697-89e18249d767"
},

{
    "id":3,
    "name":"Berry Oatmeal",
    "recommended":"Junior",

    "protein":16,
    "fiber":30,
    "carbs":35,
    "fats":9,
    "vitamins":10,

    "benefits":[
        "Supports digestion 🌿",
        "Keeps stomach full 🍽",
        "Healthy breakfast 🌞"
    ],

    "ingredients":[
        "🥣 Oats",
        "🥛 Milk",
        "🫐 Blueberries",
        "🍓 Strawberries"
    ],

    "steps":[
        "1️⃣ Boil oats with milk",
        "2️⃣ Stir for 5 minutes",
        "3️⃣ Add berries 🫐",
        "4️⃣ Mix gently",
        "5️⃣ Serve warm ✨"
    ],

    "image":"https://images.unsplash.com/photo-1517673400267-0251440c45dc"
},

{
    "id":16,
    "name":"Ragi Malt",
    "recommended":"Junior",

    "protein":18,
    "fiber":28,
    "carbs":30,
    "fats":8,
    "vitamins":16,

    "benefits":[
        "Strengthens bones 💪",
        "Rich in calcium 🥛",
        "Healthy growth drink 🌱"
    ],

    "ingredients":[
        "🌾 Ragi flour",
        "🥛 Milk",
        "🍯 Jaggery",
        "🥜 Almond powder"
    ],

    "steps":[
        "1️⃣ Boil milk gently",
        "2️⃣ Mix ragi flour carefully",
        "3️⃣ Stir continuously",
        "4️⃣ Add jaggery 🍯",
        "5️⃣ Serve warm ✨"
    ],

    "image":"ragimalt.jpg"
},

{
    "id":17,
    "name":"Vegetable Poha",
    "recommended":"Junior",

    "protein":15,
    "fiber":22,
    "carbs":40,
    "fats":10,
    "vitamins":13,

    "benefits":[
        "Light healthy breakfast 🌞",
        "Easy digestion 🌿",
        "Rich in vegetables 🥕"
    ],

    "ingredients":[
        "🌾 Poha",
        "🧅 Onion",
        "🥕 Carrot",
        "🌿 Curry leaves"
    ],

    "steps":[
        "1️⃣ Wash poha gently",
        "2️⃣ Saute vegetables 🥕",
        "3️⃣ Add poha into pan",
        "4️⃣ Mix spices carefully",
        "5️⃣ Serve warm ✨"
    ],

    "image":"poha.jpg"
},


{
    "id":4,
    "name":"Protein Smoothie",
    "recommended":"Teens",

    "protein":30,
    "fiber":15,
    "carbs":30,
    "fats":10,
    "vitamins":15,

    "benefits":[
        "Supports muscle growth 💪",
        "Boosts energy ⚡",
        "Great after workouts 🏃"
    ],

    "ingredients":[
        "🥛 Almond milk",
        "🍌 Banana",
        "🥜 Peanut butter",
        "🍫 Cocoa powder"
    ],

    "steps":[
        "1️⃣ Add ingredients into blender",
        "2️⃣ Blend for 30 seconds",
        "3️⃣ Pour into glass",
        "4️⃣ Add cocoa topping 🍫",
        "5️⃣ Enjoy chilled ✨"
    ],

    "image":"https://images.unsplash.com/photo-1623065422902-30a2d299bbe4"
},

{
    "id":5,
    "name":"Avocado Toast",
    "recommended":"Teens",

    "protein":20,
    "fiber":25,
    "carbs":25,
    "fats":20,
    "vitamins":10,

    "benefits":[
        "Healthy brain fats 🧠",
        "Keeps you full 🍽",
        "Improves focus 📚"
    ],

    "ingredients":[
        "🍞 Whole grain bread",
        "🥑 Avocado",
        "🧂 Salt",
        "🌶 Chili flakes"
    ],

    "steps":[
        "1️⃣ Toast bread slices",
        "2️⃣ Mash avocado 🥑",
        "3️⃣ Spread on toast",
        "4️⃣ Add salt and chili flakes",
        "5️⃣ Serve fresh ✨"
    ],

    "image":"https://images.unsplash.com/photo-1541519227354-08fa5d50c44d"
},

{
    "id":6,
    "name":"Berry Energy Bowl",
    "recommended":"Teens",

    "protein":18,
    "fiber":30,
    "carbs":32,
    "fats":10,
    "vitamins":10,

    "benefits":[
        "Rich in antioxidants 🫐",
        "Improves stamina ⚡",
        "Good for skin 🌸"
    ],

    "ingredients":[
        "🫐 Blueberries",
        "🍓 Strawberries",
        "🥣 Granola",
        "🥛 Yogurt"
    ],

    "steps":[
        "1️⃣ Add yogurt into bowl",
        "2️⃣ Add berries 🍓",
        "3️⃣ Sprinkle granola",
        "4️⃣ Mix gently",
        "5️⃣ Serve chilled ✨"
    ],

    "image":"https://images.unsplash.com/photo-1490474418585-ba9bad8fd0ea"
},

{
    "id":7,
    "name":"Nutty Banana Wrap",
    "recommended":"Teens",

    "protein":22,
    "fiber":18,
    "carbs":35,
    "fats":15,
    "vitamins":10,

    "benefits":[
        "Quick healthy snack 🌯",
        "Provides long-lasting energy ⚡",
        "Rich in potassium 🍌"
    ],

    "ingredients":[
        "🌯 Wheat tortilla",
        "🍌 Banana",
        "🥜 Peanut butter",
        "🍯 Honey"
    ],

    "steps":[
        "1️⃣ Spread peanut butter on tortilla",
        "2️⃣ Place banana in center 🍌",
        "3️⃣ Drizzle honey 🍯",
        "4️⃣ Roll tortilla tightly",
        "5️⃣ Slice and serve ✨"
    ],

    "image":"bananawrap.jpg"
},

{
    "id":18,
    "name":"Paneer Kathi Roll",
    "recommended":"Teens",

    "protein":28,
    "fiber":18,
    "carbs":35,
    "fats":14,
    "vitamins":5,

    "benefits":[
        "High protein snack 💪",
        "Keeps you full 🍽",
        "Great evening snack 🌇"
    ],

    "ingredients":[
        "🌯 Wheat wrap",
        "🧀 Paneer",
        "🧅 Onion",
        "🌶 Mild spices"
    ],

    "steps":[
        "1️⃣ Cook paneer lightly",
        "2️⃣ Heat tortilla 🌯",
        "3️⃣ Add paneer filling",
        "4️⃣ Roll tightly",
        "5️⃣ Serve hot ✨"
    ],

    "image":"paneerroll.jpg"
},

{
    "id":19,
    "name":"Sprouts Chaat",
    "recommended":"Teens",

    "protein":24,
    "fiber":30,
    "carbs":25,
    "fats":6,
    "vitamins":15,

    "benefits":[
        "Protein-rich healthy snack 💪",
        "Improves digestion 🌿",
        "Boosts immunity ❤️"
    ],

    "ingredients":[
        "🌱 Sprouts",
        "🍅 Tomato",
        "🧅 Onion",
        "🍋 Lemon"
    ],

    "steps":[
        "1️⃣ Add sprouts into bowl",
        "2️⃣ Chop vegetables 🍅",
        "3️⃣ Mix ingredients",
        "4️⃣ Add lemon juice 🍋",
        "5️⃣ Serve fresh ✨"
    ],

    "image":"sproutschaat.jpg"
},

{
    "id":8,
    "name":"Greek Salad",
    "recommended":"Adults",

    "protein":18,
    "fiber":22,
    "carbs":20,
    "fats":25,
    "vitamins":15,

    "benefits":[
        "Supports heart health ❤️",
        "Rich in vitamins 🥗",
        "Light and refreshing ✨"
    ],

    "ingredients":[
        "🥒 Cucumber",
        "🍅 Tomato",
        "🧀 Feta cheese",
        "🫒 Olives"
    ],

    "steps":[
        "1️⃣ Chop vegetables carefully",
        "2️⃣ Add into bowl",
        "3️⃣ Add olives and cheese",
        "4️⃣ Toss gently",
        "5️⃣ Serve fresh ✨"
    ],

    "image":"https://images.unsplash.com/photo-1546069901-ba9599a7e63c"
},

{
    "id":9,
    "name":"Oats Energy Bowl",
    "recommended":"Adults",

    "protein":20,
    "fiber":35,
    "carbs":25,
    "fats":10,
    "vitamins":10,

    "benefits":[
        "Keeps you full 🍽",
        "Good for digestion 🌿",
        "Healthy breakfast choice 🌞"
    ],

    "ingredients":[
        "🥣 Oats",
        "🥛 Milk",
        "🍯 Honey",
        "🍌 Banana"
    ],

    "steps":[
        "1️⃣ Cook oats with milk",
        "2️⃣ Stir continuously",
        "3️⃣ Add banana slices 🍌",
        "4️⃣ Pour honey 🍯",
        "5️⃣ Serve warm ✨"
    ],

    "image":"https://images.unsplash.com/photo-1517673400267-0251440c45dc"
},

{
    "id":10,
    "name":"Veggie Sandwich",
    "recommended":"Adults",

    "protein":15,
    "fiber":25,
    "carbs":35,
    "fats":10,
    "vitamins":15,

    "benefits":[
        "Quick office snack 💼",
        "Rich in fiber 🌿",
        "Provides healthy energy ⚡"
    ],

    "ingredients":[
        "🍞 Brown bread",
        "🥒 Cucumber",
        "🍅 Tomato",
        "🥬 Lettuce"
    ],

    "steps":[
        "1️⃣ Toast bread lightly",
        "2️⃣ Add vegetables 🥬",
        "3️⃣ Layer ingredients carefully",
        "4️⃣ Cut sandwich diagonally",
        "5️⃣ Serve fresh ✨"
    ],

    "image":"https://images.unsplash.com/photo-1528735602780-2552fd46c7af"
},

{
    "id":11,
    "name":"Fruit Nut Mix",
    "recommended":"Adults",

    "protein":18,
    "fiber":20,
    "carbs":30,
    "fats":20,
    "vitamins":12,

    "benefits":[
        "Healthy evening snack 🌇",
        "Rich in healthy fats 🥜",
        "Boosts energy ⚡"
    ],

    "ingredients":[
        "🥜 Almonds",
        "🥜 Cashews",
        "🍇 Raisins",
        "🍎 Dried fruits"
    ],

    "steps":[
        "1️⃣ Mix all dry fruits",
        "2️⃣ Add nuts into bowl",
        "3️⃣ Toss gently",
        "4️⃣ Store in airtight box",
        "5️⃣ Enjoy anytime ✨"
    ],

    "image":"fruitnutmix.jpg"
},
{
    "id":12,
    "name":"Vegetable Soup",
    "recommended":"Seniors",

    "protein":15,
    "fiber":30,
    "carbs":20,
    "fats":8,
    "vitamins":27,

    "benefits":[
        "Easy to digest 🌿",
        "Supports immunity ❤️",
        "Hydrating and light 💧"
    ],

    "ingredients":[
        "🥕 Carrot",
        "🥦 Broccoli",
        "🧅 Onion",
        "🥔 Potato"
    ],

    "steps":[
        "1️⃣ Chop vegetables",
        "2️⃣ Boil in water",
        "3️⃣ Add mild spices",
        "4️⃣ Simmer for 15 mins",
        "5️⃣ Serve warm ✨"
    ],

    "image":"vegetablesoup.jpg"
},

{
    "id":13,
    "name":"Soft Khichdi",
    "recommended":"Seniors",

    "protein":18,
    "fiber":20,
    "carbs":40,
    "fats":8,
    "vitamins":14,

    "benefits":[
        "Gentle on stomach 🌿",
        "Comfort food 🍲",
        "Easy digestion ✨"
    ],

    "ingredients":[
        "🍚 Rice",
        "🌾 Moong dal",
        "🥕 Vegetables",
        "🧂 Mild spices"
    ],

    "steps":[
        "1️⃣ Wash rice and dal",
        "2️⃣ Add vegetables 🥕",
        "3️⃣ Pressure cook",
        "4️⃣ Mix until soft",
        "5️⃣ Serve warm ✨"
    ],

    "image":"https://images.unsplash.com/photo-1512058564366-18510be2db19"
},

{
    "id":14,
    "name":"Turmeric Milk",
    "recommended":"Seniors",

    "protein":20,
    "fiber":5,
    "carbs":25,
    "fats":10,
    "vitamins":40,

    "benefits":[
        "Improves sleep 🌙",
        "Supports immunity ❤️",
        "Reduces inflammation 🌿"
    ],

    "ingredients":[
        "🥛 Milk",
        "🌿 Turmeric",
        "🍯 Honey",
        "🧂 Black pepper"
    ],

    "steps":[
        "1️⃣ Heat milk gently",
        "2️⃣ Add turmeric 🌿",
        "3️⃣ Stir continuously",
        "4️⃣ Add honey 🍯",
        "5️⃣ Serve warm ✨"
    ],

    "image":"turmericmilk.jpg"
},

{
    "id":15,
    "name":"Roasted Makhana",
    "recommended":"Seniors",

    "protein":14,
    "fiber":22,
    "carbs":28,
    "fats":8,
    "vitamins":28,

    "benefits":[
        "Light healthy snack 🌿",
        "Good for bones 💪",
        "Low calorie wellness snack ✨"
    ],

    "ingredients":[
        "🌰 Makhana",
        "🧈 Ghee",
        "🧂 Salt",
        "🌶 Mild spices"
    ],

    "steps":[
        "1️⃣ Heat pan gently",
        "2️⃣ Add little ghee 🧈",
        "3️⃣ Roast makhana until crispy",
        "4️⃣ Add spices and salt 🌶",
        "5️⃣ Serve warm and crunchy ✨"
    ],

    "image":"makhana.jpg"
},
]

# HOME PAGE

@app.route('/')
def home():
    return render_template("index.html")

# MUNCH / SIGNUP

@app.route('/munch', methods=['POST'])
def munch():

    name = request.form['name']
    password = request.form['password']
    phone = request.form['phone']
    age = request.form['age']

    # VALIDATIONS

    if len(password) < 6:
        return "❌ Password must be at least 6 characters"

    if not any(char.isdigit() for char in password):
        return "❌ Password must contain at least one number"

    if len(phone) != 10 or not phone.isdigit():
        return "❌ Phone number must contain exactly 10 digits"

    if int(age) < 5 or int(age) > 100:
        return "❌ Please enter a valid age"

    # CHECK USER

    cursor.execute(
        "SELECT * FROM users WHERE phone=?",
        (phone,)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        return redirect('/dashboard?user=' + existing_user[1])

    # INSERT USER

    cursor.execute(
        """
        INSERT INTO users(name,password,phone,age)
        VALUES(?,?,?,?)
        """,
        (name, password, phone, age)
    )

    conn.commit()

    return redirect('/dashboard?user=' + name)

# LOGIN PAGE


@app.route('/login', methods=['POST'])
def login():

    phone = request.form['phone']
    password = request.form['password']

    cursor.execute(
        """
        SELECT * FROM users
        WHERE phone=? AND password=?
        """,
        (phone, password)
    )

    user = cursor.fetchone()

    if user:
        return redirect('/dashboard?user=' + user[1])

    return "❌ Invalid Phone Number or Password"

# DASHBOARD

@app.route('/dashboard')
def dashboard():

    recommended = request.args.get('recommended')
    search = request.args.get('search')
    username = request.args.get('user', 'Guest')

    filtered_snacks = snacks.copy()

    if recommended:

        temp = []

        for snack in filtered_snacks:

            if snack['recommended'] == recommended:

                temp.append(snack)

        filtered_snacks = temp

    if search:

        temp = []

        for snack in filtered_snacks:

            if search.lower() in snack['name'].lower():

                temp.append(snack)

        filtered_snacks = temp

    return render_template(
        "dashboard.html",
        snacks=filtered_snacks,
        username=username
    )

# SCAN PAGE

@app.route('/scan/<int:id>')
def scan(id):

    username = request.args.get('user')

    snack = next((s for s in snacks if s['id'] == id), None)

    return render_template(
        'scan.html',
        snack=snack,
        username=username
    )

# RECIPE PAGE

@app.route('/recipe/<int:id>')
def recipe(id):

    username = request.args.get('user')

    snack = next((s for s in snacks if s['id'] == id), None)

    return render_template(
        'recipe.html',
        snack=snack,
        username=username
    )


# RUN APP

if __name__ == '__main__':
    app.run(debug=True)
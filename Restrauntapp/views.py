from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def menu(request):
    food_items = [
        {'name': 'Margherita Pizza', 'price': '₹299', 'image': 'images/food1.jpg', 'desc': 'Classic tomato, mozzarella, and fresh basil.'},
        {'name': 'Paneer Tikka', 'price': '₹249', 'image': 'images/food2.jpg', 'desc': 'Spiced cottage cheese grilled to perfection.'},
        {'name': 'Chicken Biryani', 'price': '₹349', 'image': 'images/food3.jpg', 'desc': 'Aromatic basmati rice cooked with tender chicken.'},
        {'name': 'Veg Hakka Noodles', 'price': '₹199', 'image': 'images/food4.jpg', 'desc': 'Stir-fried noodles tossed with crunchy vegetables.'},
        {'name': 'Butter Chicken', 'price': '₹329', 'image': 'images/food5.jpg', 'desc': 'Creamy tomato-based curry with succulent chicken.'},
        {'name': 'Garlic Naan', 'price': '₹69', 'image': 'images/food6.jpg', 'desc': 'Soft tandoori flatbread topped with roasted garlic.'},
        {'name': 'Caesar Salad', 'price': '₹189', 'image': 'images/food7.jpg', 'desc': 'Crisp romaine lettuce with parmesan and croutons.'},
        {'name': 'Mushroom Soup', 'price': '₹149', 'image': 'images/food8.jpg', 'desc': 'Rich and velvety roasted mushroom soup.'},
        {'name': 'Grilled Sandwich', 'price': '₹159', 'image': 'images/food9.jpg', 'desc': 'Toasted bread layered with veggies and melted cheese.'},
        {'name': 'Crispy Spring Rolls', 'price': '₹179', 'image': 'images/food10.jpg', 'desc': 'Golden fried rolls stuffed with seasoned veggies.'},
        {'name': 'Chocolate Lava Cake', 'price': '₹169', 'image': 'images/food11.jpg', 'desc': 'Warm chocolate cake with a gooey molten center.'},
        {'name': 'Mango Lassi', 'price': '₹99', 'image': 'images/food12.jpg', 'desc': 'Refreshing yogurt drink blended with sweet mangoes.'},
    ]
    return render(request, 'menu.html', {'food_items': food_items})

def administration(request):
    staff = [
        {'name': 'Arjun Mehta', 'role': 'Founder & CEO', 'image': 'images/staff1.jpg'},
        {'name': 'Priya Sharma', 'role': 'Executive Head Chef', 'image': 'images/staff2.jpg'},
        {'name': 'Rohan Verma', 'role': 'Operations Manager', 'image': 'images/staff3.jpg'},
        {'name': 'Ananya Iyer', 'role': 'Pastry & Sous Chef', 'image': 'images/staff4.jpg'},
        {'name': 'Vikram Nair', 'role': 'Hospitality Lead', 'image': 'images/staff5.jpg'},
        {'name': 'Meera Krishnan', 'role': 'Quality & Hygiene Officer', 'image': 'images/staff6.jpg'},
    ]
    return render(request, 'administration.html', {'staff': staff})

def contact(request):
    return render(request, 'contact.html')

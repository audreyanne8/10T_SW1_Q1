from pyscript import display  #using pyscript helps show the variables on the HTML page


brand_name = "Annelie" # this is a STRING
owner_name = "Audrey Anne" # this is a STRING
year_established = "2025"  # this is a STRING
popular_item_price = "₱2500" # this is a STRING
business_hours = "9AM - 6PM"  # this is a STRING
has_deliver = True            # this is a BOOLEAN
product_names = {"Tops", "Skirts", "Dresses"} # this is a SET 
product_prices = [750, 1500, 2500, 3000, 6800,] # this is a LIST 
common_allergens = ("Polyester", "Nylon", "Leather") #this is a TUPLE 
tax_rate = 0.12 # this is an INTEGER 


display(f"Welcome to {brand_name}!", target="welcome-message") #this helps in displaying the welcome message with the brand name variable that i already declared + also added in my html index

display(owner_name, target="owner-display") #this helps in displaying the owner name 
display(year_established, target="year-display") #like the rest, the target basically says where on the HTML file the variable should show in 
display(business_hours, target="hours-display")
display(popular_item_price, target="price-display")

# i ensured to display 5 variables 
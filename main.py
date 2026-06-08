import json
from datetime import datetime

# Material prices per square meter (m²)
materials = {
    "wood": 25,
    "steel": 50,
    "glass": 40,
    "concrete": 30
}


def calculate_dimensions(length, width, height):

    #Calculate floor area, wall area, total surface area, and volume based on user dimensions.

    # Area of the floor
    floor_area = length * width

    # Combined area of all four walls
    wall_area = 2 * (length * height) + 2 * (width * height)

    # Total area requiring material coverage
    total_surface_area = floor_area + wall_area

    # Total enclosed volume
    volume = length * width * height

    return {
        "floor_area": floor_area,
        "wall_area": wall_area,
        "total_surface_area": total_surface_area,
        "volume": volume
    }


def calculate_cost(surface_area, material):
   # Calculate total material cost based on surface area and selected material.
    
    price_per_m2 = materials[material]
    return surface_area * price_per_m2


def save_estimate(data):

    #Save a new estimate to estimates.json. If the file does not exist, create a new list.

    filename = "estimates.json"

    try:
        # Load existing estimates
        with open(filename, "r") as file:
            estimates = json.load(file)
    except:
        # Create empty list if file doesn't exist
        estimates = []

    # Add new estimate to the list
    estimates.append(data)

    # Save updated estimates back to file
    with open(filename, "w") as file:
        json.dump(estimates, file, indent=4)

    print("\nEstimate saved successfully!")


def view_previous_estimates():
    # Display all previously saved estimates.

    try:
        with open("estimates.json", "r") as file:
            estimates = json.load(file)

        print("\n----- Previous Estimates -----")

        # Each estimate with numbering
        for i, estimate in enumerate(estimates, start=1):
            print(f"\nEstimate {i}")
            print(f"Date: {estimate['date']}")
            print(f"Material: {estimate['material']}")
            print(f"Total Cost: ${estimate['cost']:.2f}")

    except FileNotFoundError:
        print("\nNo previous estimates found.")


def main():

    #Main program loop that handles user interaction.

    print("       Smart Budget & Cost Estimator       ")

    while True:

        # Starting main menu
        print("\n1. Create New Estimate")
        print("2. View Previous Estimates")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        # Option 1: Create a new estimate
        if choice == "1":

            # Get dimensions from user
            length = float(input("Enter length (m): "))
            width = float(input("Enter width (m): "))
            height = float(input("Enter height (m): "))

            # Display available materials and prices
            print("\nAvailable Materials:")
            for material, price in materials.items():
                print(f"{material.capitalize()} - ${price}/m²")

            # Get material selection
            material_choice = input(
                "\nChoose material: ").lower()

            # Validate material choice
            if material_choice not in materials:
                print("Invalid material selected.")
                continue

            # Calculate geometric properties
            results = calculate_dimensions(
                length, width, height)

            # Calculate total estimated cost
            total_cost = calculate_cost(
                results["total_surface_area"],
                material_choice
            )

            # Display cost breakdown
            print("\n      COST BREAKDOWN      ")
            print(f"Floor Area: {results['floor_area']:.2f} m²")
            print(f"Wall Area: {results['wall_area']:.2f} m²")
            print(
                f"Total Surface Area: {results['total_surface_area']:.2f} m²")
            print(f"Volume: {results['volume']:.2f} m³")
            print(f"Material: {material_choice.capitalize()}")
            print(
                f"Cost per m²: ${materials[material_choice]:.2f}")
            print(f"Estimated Cost: ${total_cost:.2f}")

            # Create estimate record for storage
            estimate_data = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "length": length,
                "width": width,
                "height": height,
                "material": material_choice,
                "cost": total_cost
            }

            # Save estimate to JSON file
            save_estimate(estimate_data)

        # Option 2: View saved estimates
        elif choice == "2":
            view_previous_estimates()

        # Option 3: Exit program
        elif choice == "3":
            print("Goodbye!")
            break

        # Handle invalid menu selections
        else:
            print("Invalid option.")


# Program start point
if __name__ == "__main__":
    main()
# MineEarnings

## Description

This is a simple CLI tool designed to estimate the earnings of a Minecraft server by tracking the purchased products and their quantities. You can add, remove, update, and list products, as well as increment or decrement the number of purchases. The tool calculates the total revenue based on the price and quantity of each product.

## Features

- **Add Products**: Add new products with a name and price.
- **Remove Products**: Remove existing products from the list.
- **Update Product Prices**: Change the price of a product.
- **Track Purchases**: Increment or decrement the number of purchases for each product.
- **Calculate Earnings**: Automatically calculate total earnings based on product prices and quantities.
- **Clear Screen**: Clear the console for better readability.
- **Help Command**: Display a list of available commands.
- **Exit Command**: Quit the application.

## Commands

The following commands are available in the CLI tool:

```
COMMANDS
add <name> <price>     - Add a new product
rem <name>             - Remove a product
cpr <name> <price>     - Change the price of a product
inc <name> [count]     - Increment the number of purchased products
dec <name> [count]     - Decrement the number of purchased products
cls                    - Clear the console
hlp                    - Display this help text
lst                    - List all products and calculate total earnings
ext                    - Exit the application
```

### Command Details

1. **add <name> <price>**  
   Add a new product with the specified name and price.  
   Example: `add diamond_sword 150`

2. **rem <name>**  
   Remove a product from the list by its name.  
   Example: `rem diamond_sword`

3. **cpr <name> <price>**  
   Change the price of an existing product.  
   Example: `cpr diamond_sword 200`

4. **inc <name> [count]**  
   Increment the number of purchased products. Optionally specify the count (default is 1).  
   Example: `inc diamond_sword 3`

5. **dec <name> [count]**  
   Decrement the number of purchased products. Optionally specify the count (default is 1). The count will never go below 0.  
   Example: `dec diamond_sword 2`

6. **cls**  
   Clear the console.  
   Example: `cls`

7. **hlp**  
   Display the list of available commands.  
   Example: `hlp`

8. **lst**  
   List all products along with their price, quantity, and total revenue. Also displays the total earnings.  
   Example: `lst`

9. **ext**  
   Exit the application.  
   Example: `ext`

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:
   ```bash
   cd <project-directory>
   ```

3. Run the script:
   ```bash
   python <script-name>.py
   ```

## Usage

1. Start the tool by running the script.
2. Use the commands listed above to manage products and track earnings.
3. Use `hlp` to display the commands at any time.
4. Use `lst` to view the total earnings and all product details.

## Example Workflow

```bash
> add diamond_sword 150
> add iron_pickaxe 100
> inc diamond_sword 5
> inc iron_pickaxe 2
> lst
diamond_sword: 150 x 5 = 750
iron_pickaxe: 100 x 2 = 200
Total: 950
> cpr diamond_sword 200
> lst
diamond_sword: 200 x 5 = 1000
iron_pickaxe: 100 x 2 = 200
Total: 1200
> ext
```

## Notes

- Prices and counts should be integers.
- The tool is case-insensitive for commands but case-sensitive for product names.
- The `lst` command displays the total earnings and detailed breakdown of all products.

## License

This project is licensed under the MIT License. Feel free to use, modify, and share it.

## Contributing

Contributions are welcome! If you have suggestions or improvements, feel free to open an issue or submit a pull request.
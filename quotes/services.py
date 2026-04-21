from decimal import Decimal

class PricingService:
    @staticmethod
    def calculate_line_item_price(line_item):
        """
        Pure Service logic to calculate price based on dimensions, 
        base material, and modifiers.
        """
        # Step 1: Raw Area & Perimeter (Abstracted)
        area_units = line_item.dim_x * line_item.dim_y
        # Conversion to SqFt (Industry Standard abstracted)
        area_sq_conv = area_units / Decimal('144.0') 
        perimeter_units = (line_item.dim_x + line_item.dim_y) * Decimal('2.0')

        # Step 2: Apply Minimums & Wastage from Tenant & Material
        # Note: We access the relationships through the line_item object
        wastage = line_item.quote.tenant.global_wastage_percentage
        billable_area = area_sq_conv * wastage
        
        if billable_area < line_item.base_material.min_sqft_charge:
            billable_area = line_item.base_material.min_sqft_charge

        # Step 3: Calculate Subtotals
        base_cost = billable_area * line_item.base_material.cost_per_sqft
        
        modifier_linear_cost = Decimal('0.00')
        if line_item.linear_modifier:
            modifier_linear_cost = perimeter_units * line_item.linear_modifier.cost_per_linear_unit
            
        # Summing unit modifiers
        modifier_unit_cost = sum(mod.unit_price for mod in line_item.unit_modifiers.all())

        # Step 4: Grand Total for Line Item
        return base_cost + modifier_linear_cost + modifier_unit_cost

    @staticmethod
    def update_quote_total(quote):
        """
        Calculates the aggregate total for the entire quote.
        """
        total = sum(item.calculated_price for item in quote.line_items.all())
        quote.grand_total = total
        quote.save(update_fields=['grand_total'])
        return total

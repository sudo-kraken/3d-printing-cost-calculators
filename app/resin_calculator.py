from .pricing import expected_yield, number


def calculate_resin_cost(data):
    try:
        # Extract input values
        resin_cost_per_l = number(data, "resin_cost_per_l")
        resin_ml_per_model = number(data, "resin_ml_per_model")
        resin_waste_factor = number(data, "resin_waste_factor") / 100.0
        cleaning_cost_per_l = number(data, "cleaning_cost_per_l")
        cleaning_models_per_l = number(data, "cleaning_models_per_l")
        labour_cost_ph = number(data, "labour_cost_ph")
        setup_labour_mins = number(data, "setup_labour_mins")
        finishing_labour_mins = number(data, "finishing_labour_mins")
        electricity_cost_kwh = number(data, "electricity_cost_kwh")
        printer_wattage = number(data, "printer_wattage")
        print_time_hours = number(data, "print_time_hours")
        packaging_cost = number(data, "packaging_cost")
        shipping_cost = number(data, "shipping_cost")
        batch_size, sellable_models = expected_yield(data)
        occupancy_charge_per_hour = number(data, "occupancy_charge_per_hour")
        profit_margin = number(data, "profit_margin") / 100.0

        # Calculations
        resin_cost_per_ml = resin_cost_per_l / 1000.0
        total_resin_usage = resin_ml_per_model * (1 + resin_waste_factor)
        resin_cost_per_model = total_resin_usage * resin_cost_per_ml

        if not cleaning_models_per_l:
            raise ValueError("Models cleaned per litre must be greater than zero")
        cleaning_cost_per_model = cleaning_cost_per_l / cleaning_models_per_l

        setup_labour_cost = (setup_labour_mins / 60) * labour_cost_ph
        finishing_labour_cost = (finishing_labour_mins / 60) * labour_cost_ph

        kwh_used = (printer_wattage * print_time_hours) / 1000.0
        electricity_cost = kwh_used * electricity_cost_kwh

        occupancy_charge = occupancy_charge_per_hour * print_time_hours

        per_model_cost = (
            resin_cost_per_model + cleaning_cost_per_model + finishing_labour_cost + packaging_cost + shipping_cost
        )
        total_batch_cost = per_model_cost * batch_size + setup_labour_cost + electricity_cost + occupancy_charge

        cost_per_model = total_batch_cost / sellable_models

        return {
            "success": True,
            "kwh_used": kwh_used,
            "electricity_cost": electricity_cost,
            "resin_cost": resin_cost_per_model * batch_size,
            "postage": packaging_cost * batch_size + shipping_cost * batch_size,
            "labour_cost": setup_labour_cost + finishing_labour_cost * batch_size,
            "occupancy_cost": occupancy_charge,
            "pre_profit_batch_cost": total_batch_cost,
            "pre_profit_model_cost": cost_per_model,
            "post_profit_batch_cost": total_batch_cost * (1 + profit_margin),
            "post_profit_model_cost": cost_per_model * (1 + profit_margin),
        }

    except (KeyError, ValueError, OverflowError) as e:
        raise ValueError(f"Error in resin cost calculation: {e}") from e

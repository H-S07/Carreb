def calculate_running_cost(fuel_type, annual_km):
    #Business Logic for the Cost Estimator 
    cost_per_km = {
        'petrol' : 0.15,
        'diesel' : 0.14,
        'ev' : 0.05
    }
    current_rate = cost_per_km.get(fuel_type.lower(),0.15)
    ev_rate = cost_per_km.get('ev')

    annual_cost = annual_km * current_rate
    ev_annual_cost = annual_km * ev_rate

    return {
        'annual_cost' : round(annual_cost, 2),
        'estimated_savings' : round(annual_cost -ev_annual_cost, 2)
    }



    
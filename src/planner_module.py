def plan_itinerary(destinations, max_hours=8):
    itinerary = []
    total_time = 0
    for stop in destinations:
        visit_time = 1.5
        travel_time = 0.5
        if total_time + visit_time + travel_time <= max_hours:
            itinerary.append(stop)
            total_time += visit_time + travel_time
    return itinerary
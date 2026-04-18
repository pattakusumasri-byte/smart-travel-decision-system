def can_travel(distance_mi, is_raining, has_bike, has_car, has_ride_share_app):
    
    if distance_mi == 0:
        return False

    elif distance_mi <= 1:
        if not is_raining:
            return True
        else:
            return False

    elif 1 < distance_mi <= 6:
        if has_bike and not is_raining:
            return True
        else:
            return False

    elif distance_mi > 6:
        if has_car or has_ride_share_app:
            return True
        else:
            return False


print(can_travel(4, True, False, False, False))

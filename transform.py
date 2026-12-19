
def transform_users(data):
    """loop through the data and return required fields"""
    transformed_data = []
    for info in data:
        if ((type(info.get('id')) is not int or
            not info.get('id')) or
            not info.get('name') or
            not info.get('email') or
            not info.get('address', {}).get('city') or
            not info.get('company', {}).get('name')):
            continue

        user_data = {}
        user_data['id'] = info['id']
        user_data['name'] = info['name']
        user_data['email'] = info['email']
        user_data['city'] = info['address']['city']
        user_data['company'] = info['company']['name']
        transformed_data.append(user_data)

    return transformed_data 
        

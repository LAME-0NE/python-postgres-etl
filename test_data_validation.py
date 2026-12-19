# Test that transform_users() skips records with invalid or missing fields.

from transform import transform_users

test_data = [
    {
        'id': 1,
        'name': 'Rahul',
        'email': 'rahul@example.com',
        'address': {'city': 'Nagpur'},
        'company': {'name': 'ABC'}
    },
    {
        'id': 2,
        'name': 'Priya',
        'email': '',
        'address': {'city': 'Pune'},
        'company': {'name': 'XYZ'}
    },
    {
    'id': 3,
    'name': 'Amit',
    'email': 'amit@example.com',
    'company': {'name': 'ABC'}
    },
    {
    'id': '3',
    'name': 'Amit',
    'email': 'amit@example.com',
    'address': {'city': 'Pune'},
    'company': {'name': 'ABC'}
    },
    {
    'id': 0,
    'name': 'Priya',
    'email': 'priya@example.com',
    'address': {'city': 'Mumbai'},
    'company': {'name': 'XYZ'}
    },
    {
    'id': True,
    'name': 'Test User',
    'email': 'test@example.com',
    'address': {'city': 'Nagpur'},
    'company': {'name': 'ABC'}
    }
]

result = transform_users(test_data)

print(result)
print("Total valid users:", len(result))
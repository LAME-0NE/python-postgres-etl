from db_connection import get_connection

def load_users(data):
    """Get filtered users list from transformed_data load it into PostgreSQL database """
    with get_connection() as connection:
        with connection.cursor() as cursor:
            for user in data:
                cursor.execute(
                    """
                    INSERT INTO users (id, name, email, city, company)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (id) 
                    DO UPDATE SET
                        name = EXCLUDED.name,
                        email = EXCLUDED.email,
                        city = EXCLUDED.city,
                        company = EXCLUDED.company
                    """,
                    (
                        user['id'], 
                        user['name'],
                        user['email'], 
                        user['city'], 
                        user['company']  
                    )                
                )


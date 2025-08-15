import json
from app.models.user import User

def test_register_user(client):
    """Test user registration."""
    res = client.post('/auth/register', data=json.dumps({
        'email': 'test@example.com',
        'password': 'password',
        'full_name': 'Test User',
        'company_name': 'Test Company'
    }), content_type='application/json')
    assert res.status_code == 201
    data = json.loads(res.data)
    assert 'token' in data
    assert 'user_id' in data
    assert data['message'] == 'User registered successfully.'

def test_register_existing_user(client):
    """Test registration with an existing email."""
    client.post('/auth/register', data=json.dumps({
        'email': 'test@example.com',
        'password': 'password',
        'full_name': 'Test User',
        'company_name': 'Test Company'
    }), content_type='application/json')

    res = client.post('/auth/register', data=json.dumps({
        'email': 'test@example.com',
        'password': 'password123',
        'full_name': 'Another User',
        'company_name': 'Another Company'
    }), content_type='application/json')
    assert res.status_code == 409
    data = json.loads(res.data)
    assert data['error'] == 'User with this email already exists.'

def test_login_user(client):
    """Test user login."""
    client.post('/auth/register', data=json.dumps({
        'email': 'test@example.com',
        'password': 'password',
        'full_name': 'Test User',
        'company_name': 'Test Company'
    }), content_type='application/json')

    res = client.post('/auth/login', data=json.dumps({
        'email': 'test@example.com',
        'password': 'password'
    }), content_type='application/json')
    assert res.status_code == 200
    data = json.loads(res.data)
    assert 'token' in data
    assert 'user_id' in data

def test_login_wrong_password(client):
    """Test login with wrong password."""
    client.post('/auth/register', data=json.dumps({
        'email': 'test@example.com',
        'password': 'password',
        'full_name': 'Test User',
        'company_name': 'Test Company'
    }), content_type='application/json')

    res = client.post('/auth/login', data=json.dumps({
        'email': 'test@example.com',
        'password': 'wrongpassword'
    }), content_type='application/json')
    assert res.status_code == 401
    data = json.loads(res.data)
    assert data['error'] == 'Invalid email or password'

def test_login_nonexistent_user(client):
    """Test login with a non-existent user."""
    res = client.post('/auth/login', data=json.dumps({
        'email': 'nouser@example.com',
        'password': 'password'
    }), content_type='application/json')
    assert res.status_code == 401
    data = json.loads(res.data)
    assert data['error'] == 'Invalid email or password'

def test_register_invalid_data(client):
    """Test registration with invalid data (missing email)."""
    res = client.post('/auth/register', data=json.dumps({
        'password': 'password',
        'full_name': 'Test User',
        'company_name': 'Test Company'
    }), content_type='application/json')
    assert res.status_code == 400
    data = json.loads(res.data)
    assert 'error' in data
    assert data['error'] == 'Invalid input'

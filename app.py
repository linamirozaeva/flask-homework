from flask import Flask, request, jsonify
from models import AdvertisementManager

app = Flask(__name__)
ad_manager = AdvertisementManager()


# Вспомогательная функция для проверки данных
def validate_ad_data(data, required_fields=None):
    if required_fields is None:
        required_fields = ['title', 'description', 'owner']

    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"Missing required field: {field}"

    return True, ""


# Роут для создания объявления (POST)
@app.route('/api/advertisements', methods=['POST'])
def create_advertisement():
    data = request.get_json()

    # Проверяем наличие обязательных полей
    is_valid, error_message = validate_ad_data(data)
    if not is_valid:
        return jsonify({'error': error_message}), 400

    # Создаем объявление
    ad = ad_manager.create_advertisement(
        title=data['title'],
        description=data['description'],
        owner=data['owner']
    )

    if ad:
        return jsonify({
            'message': 'Advertisement created successfully',
            'advertisement': ad.to_dict()
        }), 201
    else:
        return jsonify({'error': 'Failed to create advertisement'}), 400


# Роут для получения всех объявлений (GET)
@app.route('/api/advertisements', methods=['GET'])
def get_all_advertisements():
    ads = ad_manager.get_all_advertisements()
    return jsonify({
        'advertisements': [ad.to_dict() for ad in ads],
        'count': len(ads)
    }), 200


# Роут для получения конкретного объявления (GET)
@app.route('/api/advertisements/<int:ad_id>', methods=['GET'])
def get_advertisement(ad_id):
    ad = ad_manager.get_advertisement(ad_id)
    if ad:
        return jsonify({'advertisement': ad.to_dict()}), 200
    else:
        return jsonify({'error': 'Advertisement not found'}), 404


# Роут для обновления объявления (PUT)
@app.route('/api/advertisements/<int:ad_id>', methods=['PUT'])
def update_advertisement(ad_id):
    data = request.get_json()

    # Проверяем, существует ли объявление
    ad = ad_manager.get_advertisement(ad_id)
    if not ad:
        return jsonify({'error': 'Advertisement not found'}), 404

    # Обновляем объявление
    updated_ad = ad_manager.update_advertisement(
        ad_id,
        title=data.get('title'),
        description=data.get('description'),
        owner=data.get('owner')
    )

    if updated_ad:
        return jsonify({
            'message': 'Advertisement updated successfully',
            'advertisement': updated_ad.to_dict()
        }), 200
    else:
        return jsonify({'error': 'Failed to update advertisement'}), 400


# Роут для удаления объявления (DELETE)
@app.route('/api/advertisements/<int:ad_id>', methods=['DELETE'])
def delete_advertisement(ad_id):
    success = ad_manager.delete_advertisement(ad_id)
    if success:
        return jsonify({'message': 'Advertisement deleted successfully'}), 200
    else:
        return jsonify({'error': 'Advertisement not found'}), 404


# Обработчик ошибок для неверных запросов
@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request'}), 400


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({'error': 'Method not allowed'}), 405


# Корневой роут
@app.route('/')
def home():
    return jsonify({
        'message': 'Advertisement API',
        'endpoints': {
            'GET /api/advertisements': 'Get all advertisements',
            'GET /api/advertisements/<id>': 'Get specific advertisement',
            'POST /api/advertisements': 'Create new advertisement',
            'PUT /api/advertisements/<id>': 'Update advertisement',
            'DELETE /api/advertisements/<id>': 'Delete advertisement'
        }
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
import os
import uuid

import boto3
from flask import Flask, jsonify, make_response, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


dynamodb_client = boto3.client('dynamodb')

if os.environ.get('IS_OFFLINE'):
    dynamodb_client = boto3.client(
        'dynamodb', region_name='localhost', endpoint_url='http://localhost:8000'
    )


WISHES_TABLE = os.environ['WISHES_TABLE']


@app.route('/wishes/<string:wish_uuid>')
def get_wish(wish_uuid):
    result = dynamodb_client.get_item(
        TableName=WISHES_TABLE, Key={'wishUUID': {'S': wish_uuid}}
    )
    item = result.get('Item')
    if not item:
        return jsonify({'error': 'Could not find wish with provided "wishUUID"'}), 404

    return jsonify(
        {'wishUUID': item.get('wishUUID').get('S'), 'name': item.get('name').get('S'), 'wish': item.get('wish').get('S')}
    )

@app.route('/wishes', methods=['GET'])
def get_wishes():
    result = dynamodb_client.scan(
        TableName=WISHES_TABLE
    )
    items = result.get('Items')
    if not items:
        return jsonify({'error': 'No items were found'}), 404
    items_formated = list(map(lambda x: {"name": x.get("name").get("S"), "wishUUID": x.get("wishUUID").get("S"), "wish": x.get("wish").get("S")}, items))
    return jsonify({
        "items": items_formated
    })

@app.route('/wishes', methods=['POST'])
def create_wish():
    wish_uuid = str(uuid.uuid1())
    name = request.json.get('name')
    wish = request.json.get("wish")
    if len(name) > 40 or len(wish) > 500:
        return jsonify({"error": "Name or wish exceed their max length"}), 400
    # if not wish_uuid or not name:
    #     return jsonify({'error': 'Please provide both "wishUUID" and "name"'}), 400

    dynamodb_client.put_item(
        TableName=WISHES_TABLE, Item={'wishUUID': {'S': wish_uuid}, 'name': {'S': name}, 'wish': {'S': wish}}
    )

    return jsonify({'wishUUID': wish_uuid, 'name': name, 'wish': wish})


@app.errorhandler(404)
def resource_not_found(e):
    return make_response(jsonify(error='Not found!'), 404)

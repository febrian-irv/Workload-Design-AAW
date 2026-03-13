import json

import pika

credentials = pika.PlainCredentials('febrian', '1234')

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', credentials=credentials)
)

channel = connection.channel()

channel.queue_declare(queue='order_events')


def callback(ch, method, properties, body):
    message = json.loads(body)
    data = message["data"]
    print(f" [x] {message['event']} | Order {data['order_id']} | {data['email']} | {data['item']} x{data['quantity']} | Rp {data['total']:,.0f}")


channel.basic_consume(
    queue='order_events',
    on_message_callback=callback,
    auto_ack=True,
)

print(" [*] Waiting for events. To exit press CTRL+C")

channel.start_consuming()

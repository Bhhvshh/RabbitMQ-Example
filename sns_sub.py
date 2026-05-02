# sns_subscriber.py
import pika
import uuid

def subscribe_to_topic(topic_name):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()

    # Create the fanout exchange (topic)
    channel.exchange_declare(exchange=topic_name, exchange_type='fanout', durable=True)

    # Create a unique queue for this subscriber
    queue_name = f"{topic_name}_{uuid.uuid4().hex[:6]}"
    channel.queue_declare(queue=queue_name, exclusive=True)

    # Bind queue to exchange
    channel.queue_bind(exchange=topic_name, queue=queue_name)

    def callback(ch, method, properties, body):
        print(f"[{queue_name}] Received: {body.decode()}")

    channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
    print(f"[*] Subscribed {queue_name} to topic {topic_name}. Waiting for messages...")
    channel.start_consuming()

if __name__ == "__main__":
    subscribe_to_topic("sns_topic")

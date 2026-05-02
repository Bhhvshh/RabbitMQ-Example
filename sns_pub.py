# sns_publisher.py
import pika

def publish_message(topic_name, message):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()

    # Create fanout exchange
    channel.exchange_declare(exchange=topic_name, exchange_type='fanout', durable=True)

    # Publish message
    channel.basic_publish(exchange=topic_name, routing_key='', body=message.encode())

    print(f"[x] Published to topic {topic_name}: {message}")
    connection.close()

if __name__ == "__main__":
    publish_message("sns_topic", "Breaking news: RabbitMQ simulates SNS!")

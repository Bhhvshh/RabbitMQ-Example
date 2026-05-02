# sqs_producer.py
import pika

def send_message(queue_name, message):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()

    # Declare queue (durable ensures persistence)
    channel.queue_declare(queue=queue_name, durable=True)

    # Publish message
    channel.basic_publish(
        exchange='',
        routing_key=queue_name,
        body=message.encode(),
        properties=pika.BasicProperties(delivery_mode=2)  # make message persistent
    )

    print(f"[x] Sent to {queue_name}: {message}")
    connection.close()

if __name__ == "__main__":
    send_message("sqs_queue", "Hello from SQS-style RabbitMQ!")

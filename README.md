# Async Communication with RabbitMQ

This project contains two small Python examples that demonstrate asynchronous messaging with RabbitMQ using the `pika` client:

- `sns_pub.py` and `sns_sub.py` simulate an SNS-style publish/subscribe flow using a fanout exchange.
- `sqs_pro.py` and `sqs_con.py` simulate an SQS-style producer/consumer flow using a durable queue.

## Prerequisites

- Python 3.8 or later
- RabbitMQ running locally on `localhost`
- The `pika` package installed

Install the Python dependency with:

```bash
pip install -r requirements.txt
```

## Project Files

- `sns_pub.py`: publishes a message to a fanout exchange named `sns_topic`
- `sns_sub.py`: subscribes to the `sns_topic` exchange and prints incoming messages
- `sqs_pro.py`: sends a persistent message to a durable queue named `sqs_queue`
- `sqs_con.py`: consumes messages from `sqs_queue` and acknowledges them

## Running the Examples

### SNS-style publish/subscribe

1. Start one or more subscribers:

```bash
python sns_sub.py
```

2. Publish a message:

```bash
python sns_pub.py
```

Each subscriber receives the message because the exchange type is `fanout`.

### SQS-style queueing

1. Start the consumer:

```bash
python sqs_con.py
```

2. Send a message:

```bash
python sqs_pro.py
```

The consumer receives the message from the durable queue and acknowledges it after processing.

## Notes

- All scripts connect to RabbitMQ on `localhost` using the default connection settings.
- You can change the topic or queue names in the scripts if you want to experiment with different messaging channels.
- To stop a consumer or subscriber, use `Ctrl+C` in the terminal.

## Example Output

SNS-style publisher:

```text
[x] Published to topic sns_topic: Breaking news: RabbitMQ simulates SNS!
```

SQS-style producer:

```text
[x] Sent to sqs_queue: Hello from SQS-style RabbitMQ!
```

const mqtt = require('mqtt');

class MQTTService {
  constructor() {
    this.client = null;
    this.messageHandler = null;
    this.connected = false;
    this.init();
  }

  init() {
    const brokerUrl = process.env.MQTT_BROKER_URL || 'mqtt://broker.emqx.io';
    const topic = process.env.MQTT_TOPIC || 'erp/iot/#';

    console.log(`Connecting to MQTT broker: ${brokerUrl}`);

    this.client = mqtt.connect(brokerUrl, {
      clientId: `erp_ai_${Math.random().toString(16).substr(2, 8)}`,
      clean: true,
      connectTimeout: 4000,
      reconnectPeriod: 1000,
    });

    this.client.on('connect', () => {
      console.log('✅ Connected to MQTT broker');
      this.connected = true;
      
      this.client.subscribe(topic, (err) => {
        if (err) {
          console.error('Failed to subscribe to topic:', err);
        } else {
          console.log(`📬 Subscribed to topic: ${topic}`);
        }
      });
    });

    this.client.on('message', (topic, payload) => {
      try {
        const message = payload.toString();
        let parsedMessage;
        
        try {
          parsedMessage = JSON.parse(message);
        } catch (e) {
          parsedMessage = message;
        }

        if (this.messageHandler) {
          this.messageHandler(topic, parsedMessage);
        }
      } catch (error) {
        console.error('Error handling MQTT message:', error);
      }
    });

    this.client.on('error', (error) => {
      console.error('MQTT Error:', error);
      this.connected = false;
    });

    this.client.on('offline', () => {
      console.log('⚠️ MQTT client offline');
      this.connected = false;
    });

    this.client.on('reconnect', () => {
      console.log('🔄 Reconnecting to MQTT broker...');
    });
  }

  onMessage(handler) {
    this.messageHandler = handler;
  }

  publish(topic, message) {
    if (this.client && this.connected) {
      const payload = typeof message === 'string' ? message : JSON.stringify(message);
      this.client.publish(topic, payload);
      return true;
    }
    return false;
  }

  isConnected() {
    return this.connected;
  }

  disconnect() {
    if (this.client) {
      this.client.end();
      this.connected = false;
    }
  }
}

module.exports = new MQTTService();


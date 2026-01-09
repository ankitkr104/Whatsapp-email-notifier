const { Client, LocalAuth } = require('whatsapp-web.js');
const express = require('express');
const qrcode = require('qrcode-terminal');

const app = express();
app.use(express.json());

// Initialize WhatsApp client with better error handling
const client = new Client({
    authStrategy: new LocalAuth(),
    puppeteer: {
        headless: true,
        args: [
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-dev-shm-usage',
            '--disable-accelerated-2d-canvas',
            '--no-first-run',
            '--no-zygote',
            '--disable-gpu'
        ]
    }
});

let isReady = false;
let isInitializing = false;

// Generate QR code for authentication
client.on('qr', (qr) => {
    console.log('\n🔗 Scan this QR code with your WhatsApp:');
    qrcode.generate(qr, { small: true });
    console.log('\n📱 Open WhatsApp → Settings → Linked Devices → Link a Device');
});

// Client is ready
client.on('ready', () => {
    console.log('✅ WhatsApp Client is ready!');
    console.log('🚀 API Server running on http://localhost:3001');
    console.log('\n📡 Available endpoints:');
    console.log('  POST /api/sendText - Send text message');
    console.log('  GET  /status      - Check connection status');
    isReady = true;
    isInitializing = false;
});

// Handle authentication
client.on('authenticated', () => {
    console.log('🔐 WhatsApp authenticated successfully!');
});

client.on('auth_failure', (msg) => {
    console.error('❌ Authentication failed:', msg);
    isInitializing = false;
});

// Handle disconnection
client.on('disconnected', (reason) => {
    console.log('📱 WhatsApp disconnected:', reason);
    isReady = false;
    isInitializing = false;
});

// Handle errors
client.on('error', (error) => {
    console.error('❌ WhatsApp client error:', error.message);
    isReady = false;
    isInitializing = false;
});

// API endpoint to send text messages
app.post('/api/sendText', async (req, res) => {
    try {
        if (!isReady) {
            return res.status(503).json({ 
                error: 'WhatsApp client not ready. Please scan QR code first.',
                ready: isReady,
                initializing: isInitializing
            });
        }

        const { chatId, text, session } = req.body;
        
        if (!chatId || !text) {
            return res.status(400).json({ 
                error: 'Missing required fields: chatId and text' 
            });
        }

        // Add retry logic for message sending
        let attempts = 0;
        const maxAttempts = 3;
        
        while (attempts < maxAttempts) {
            try {
                const message = await client.sendMessage(chatId, text);
                
                res.json({ 
                    success: true, 
                    messageId: message.id._serialized,
                    timestamp: new Date().toISOString()
                });
                
                console.log(`📤 Message sent to ${chatId}: ${text.substring(0, 50)}...`);
                return;
                
            } catch (sendError) {
                attempts++;
                console.log(`⚠️ Send attempt ${attempts} failed:`, sendError.message);
                
                if (attempts >= maxAttempts) {
                    throw sendError;
                }
                
                // Wait before retry
                await new Promise(resolve => setTimeout(resolve, 1000));
            }
        }
        
    } catch (error) {
        console.error('❌ Error sending message:', error.message);
        res.status(500).json({ 
            error: 'Failed to send message', 
            details: error.message 
        });
    }
});

// Status endpoint
app.get('/status', (req, res) => {
    res.json({ 
        ready: isReady,
        initializing: isInitializing,
        timestamp: new Date().toISOString()
    });
});

// Health check endpoint
app.get('/', (req, res) => {
    res.json({ 
        message: 'WhatsApp API Server is running!',
        ready: isReady,
        initializing: isInitializing,
        endpoints: {
            'POST /api/sendText': 'Send text message',
            'GET /status': 'Check connection status'
        }
    });
});

// Start server
const PORT = 3001;
app.listen(PORT, () => {
    console.log('🌟 Starting WhatsApp API Server...');
    console.log(`📡 Server will be available at http://localhost:${PORT}`);
    console.log('⏳ Initializing WhatsApp client...');
});

// Initialize WhatsApp client with error handling
async function initializeClient() {
    try {
        isInitializing = true;
        await client.initialize();
    } catch (error) {
        console.error('❌ Failed to initialize WhatsApp client:', error.message);
        console.log('🔄 Retrying in 5 seconds...');
        isInitializing = false;
        setTimeout(initializeClient, 5000);
    }
}

// Start initialization
initializeClient();

// Handle process termination
process.on('SIGINT', async () => {
    console.log('\n🛑 Shutting down WhatsApp API Server...');
    try {
        await client.destroy();
    } catch (error) {
        console.log('Error during cleanup:', error.message);
    }
    process.exit(0);
});

// Handle uncaught exceptions
process.on('uncaughtException', (error) => {
    console.error('❌ Uncaught Exception:', error.message);
    console.log('🔄 Restarting client...');
    isReady = false;
    isInitializing = false;
    setTimeout(initializeClient, 3000);
});

process.on('unhandledRejection', (reason, promise) => {
    console.error('❌ Unhandled Rejection at:', promise, 'reason:', reason);
    console.log('🔄 Continuing...');
});
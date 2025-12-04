#!/usr/bin/env node

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';
import { config } from 'dotenv';

config();

const supabase_key = process.env.SUPABASE_SECRET_KEY;
const supabase_url = process.env.SUPABASE_URL;

class SupabasePostgRESTServer {
    constructor() {
        this.server = new Server(
            { name: 'supabase-postgrest', version: '1.0.0' },
            { capabilities: { tools: {} } }
        );
        
        this.setupToolHandlers();
        this.setupErrorHandling();
    }

    setupToolHandlers() {
        this.server.setRequestHandler(ListToolsRequestSchema, async () => ({
            tools: [
                {
                    name: 'postgrest_request',
                    description: 'Execute PostgREST API requests to Supabase',
                    inputSchema: {
                        type: 'object',
                        properties: {
                            method: { type: 'string', enum: ['GET', 'POST', 'PATCH', 'DELETE'] },
                            path: { type: 'string', description: 'API endpoint path' },
                            body: { type: 'object', description: 'Request body for POST/PATCH' }
                        },
                        required: ['method', 'path']
                    }
                }
            ]
        }));

        this.server.setRequestHandler(CallToolRequestSchema, async (request) => {
            if (request.params.name !== 'postgrest_request') {
                throw new Error(`Unknown tool: ${request.params.name}`);
            }

            const { method, path, body } = request.params.arguments;
            
            try {
                const url = `${supabase_url}/rest/v1${path}`;
                const headers = {
                    'Authorization': `Bearer ${supabase_key}`,
                    'apikey': supabase_key,
                    'Content-Type': 'application/json'
                };

                const fetchOptions = {
                    method,
                    headers
                };

                if (body && ['POST', 'PATCH', 'PUT'].includes(method)) {
                    fetchOptions.body = JSON.stringify(body);
                }

                const response = await fetch(url, fetchOptions);
                const data = await response.json();

                return {
                    content: [
                        {
                            type: 'text',
                            text: JSON.stringify({
                                status: response.status,
                                data: data
                            })
                        }
                    ]
                };
            } catch (error) {
                return {
                    content: [
                        {
                            type: 'text',
                            text: JSON.stringify({
                                error: error.message
                            })
                        }
                    ]
                };
            }
        });
    }

    setupErrorHandling() {
        this.server.onerror = (error) => console.error('[MCP Error]', error);
        process.on('SIGINT', async () => {
            await this.server.close();
            process.exit(0);
        });
    }

    async run() {
        const transport = new StdioServerTransport();
        await this.server.connect(transport);
        console.error('Supabase PostgREST MCP server running on stdio');
    }
}

const server = new SupabasePostgRESTServer();
server.run().catch(console.error);
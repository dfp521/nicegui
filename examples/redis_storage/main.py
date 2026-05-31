#!/usr/bin/env python3
import os

from nicegui import app, ui


@ui.page('/')
async def index():
    ui.input('general').bind_value(app.storage.general, 'text')
    ui.input('user').bind_value(app.storage.user, 'text')
    await ui.context.client.connected()
    ui.input('tab').bind_value(app.storage.tab, 'text')


ui.run(storage_secret=os.environ.get('STORAGE_SECRET', 'your-private-key-to-secure-the-browser-session-cookie'))

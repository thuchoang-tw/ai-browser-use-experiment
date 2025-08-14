from typing import List

from browser_use.controller.service import Controller
from browser_use.llm import ChatGoogle
from browser_use.llm import ChatOpenAI
from browser_use import Agent
from browser_use import Agent, BrowserSession
from dotenv import load_dotenv
load_dotenv()
from pydantic import BaseModel
import asyncio

llm = ChatGoogle(model='gemini-2.0-flash-exp')
browser_session = BrowserSession(
    # Path to a specific Chromium-based executable (optional)
    executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',  # macOS
    # For Windows: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
    # For Linux: '/usr/bin/google-chrome'

    # Use a specific data directory on disk (optional, set to None for incognito)
    user_data_dir='~/.config/browseruse/profiles/default',   # this is the default
    # ... any other BrowserProfile or playwright launch_persistnet_context config...
    # headless=False,
)

# Define the output format as a Pydantic model


async def main():

    agent = Agent(
        task=(
            'Important : I am UI Automation tester validating the tasks'
            'Open website https://www.saucedemo.com/'
            'Login with username and password. login Details available in the same page'
            'After login, select first 2 products and add them to cart'
            'Then checkout and store the total value you see in screen'
            'Increase the quantity of any product and check if total value update accordingly'
            'checkout and fill in first name, last name and zip code: thuc, hoang, 70000  '
            'verify check out overview is shown and finish'
            'verify text is shown: Thank you for order!'
        ),
        sensitive_data={
            'https://www.saucedemo.com/': {
                'x_username': 'standard_user',
                'x_password': 'secret_sauce',  # 'x_placeholder': '<actual secret value>',
            },
        },
        llm=llm,
        browser_session=browser_session,
    )

    result = await agent.run()
    print(result.final_result())
    await browser_session.close()

asyncio.run(main())
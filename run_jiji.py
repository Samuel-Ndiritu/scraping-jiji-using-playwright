from jiji.jiji_main import Jiji

bot=Jiji()
#bot.session_save()
bot.perform_search_conditions('Apartments and houses for sale')
bot.set_filters()
bot.scroll()
links=bot.get_links()
bot.scrape_data(links)
bot.close()
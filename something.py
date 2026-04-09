# Программа для помощи в публикации моих Telegram прокси

from urllib.parse import urlparse, parse_qs



telegram_channel_id = '@proxy_by_li'



def create_text_publication (link):

	parsed_link = urlparse (link)
	params = parse_qs (parsed_link.query)

	server = params.get ('server', [''])[0]
	port = params.get ('port', [''])[0]
	secret = params.get ('secret', [''])[0]

	text = (
		f'**Сервер**: `{server}`\n'
		f'**Порт**: `{port}`\n'
		f'**Ключ**: `{secret}`\n'
		f'**Ссылка**: `{link}`\n'
		f'- - - - - - - -\n'
		f'[Подключить по ссылке]({link})\n'
		f'- - - - - - - -\n'
		f'{telegram_channel_id}'
	)

	return text



def create_text_button (link):

	text = f'Подключить - {link}'

	return text



while True:

	print ()
	link = input ('Введите ссылку на Telegram прокси (формат https://...): ')
	print ()
	print ('---------------')
	print ()
	print (create_text_publication (link))
	print ()
	print ('---------------')
	print ()
	print (create_text_button (link))
	print ()
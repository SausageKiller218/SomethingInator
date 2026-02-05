import urllib
import numpy as np
import cairosvg
import telebot
import cv2

bot = telebot.TeleBot("Токен")
@bot.message_handler(commands=['start', 'help'])
def hello(message):
	bot.reply_to(message, "Пришли мне Картинку или Файл!")
@bot.message_handler(content_types=["photo"])

def resize(message):
	req = urllib.request.urlopen(bot.get_file_url(message.photo[-1].file_id))
	arr = np.asarray(bytearray(req.read()), dtype=np.uint8)
	img = cv2.imdecode(arr, -1)
	size_x = img.shape[1]
	size_y = img.shape[0]
	if(size_x>size_y):
		aspect_ratio = size_x/size_y
		width = int(512)
		height = int(width/aspect_ratio)
		dim = (width, height)
	else:
		aspect_ratio = size_y/size_x
		width = int(512)
		height = int(width/aspect_ratio)
		dim = (height, width)
 
	resized = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)

	cv2.imencode(".png", resized)[1].tofile('Перешли меня! ^^.png')
	bot.send_document(message.chat.id, document=telebot.types.InputFile("Перешли меня! ^^.png"), caption=":3", reply_to_message_id=message.message_id)

@bot.message_handler(content_types=["document"])
def resize_document(message):
	req = urllib.request.urlopen(bot.get_file_url(message.document.file_id))
	arr = np.asarray(bytearray(req.read()), dtype=np.uint8)
	try:
		img = cv2.imdecode(arr, -1)
		size_x = img.shape[1]
		size_y = img.shape[0]
	except AttributeError:
		cairosvg.svg2png(url=bot.get_file_url(message.document.file_id), write_to='pnged.png')
		img = cv2.imread('pnged.png', cv2.IMREAD_UNCHANGED)
		size_x = img.shape[1]
		size_y = img.shape[0]
		if(size_x>size_y):
			aspect_ratio = size_x/size_y
			width = int(512)
			height = int(width/aspect_ratio)
			dim = (width, height)
		else:
			aspect_ratio = size_y/size_x
			width = int(512)
			height = int(width/aspect_ratio)
			dim = (height, width)
		resized = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)
		cv2.imencode(".png", resized)[1].tofile('Перешли меня! ^^.png')
		bot.send_document(message.chat.id, document=telebot.types.InputFile("Перешли меня! ^^.png"), caption=":3", reply_to_message_id=message.message_id)
	else:
		if(size_x>size_y):
			aspect_ratio = size_x/size_y
			width = int(512)
			height = int(width/aspect_ratio)
			dim = (width, height)
		else:
			aspect_ratio = size_y/size_x
			width = int(512)
			height = int(width/aspect_ratio)
			dim = (height, width)
		resized = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)
		cv2.imencode(".png", resized)[1].tofile('Перешли меня! ^^.png')
		bot.send_document(message.chat.id, document=telebot.types.InputFile("Перешли меня! ^^.png"), caption=":3", reply_to_message_id=message.message_id)

bot.infinity_polling()

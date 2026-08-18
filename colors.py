class Colors:
	template = (33, 34, 38)
	red = (255, 0, 0)
	green = (0, 255, 0)
	blue = (0, 0, 255)
	yellow = (255, 255, 0)
	cyan = (0, 255, 255)
	magenta = (255, 0, 255)
	white = (255, 255, 255)
	dark_blue = (44, 44, 127)
	light_blue = (59, 85, 162)
	
	@classmethod 
	def get_ceil_colors(cls):
		return [cls.template, cls.red, cls.green, cls.blue, cls.yellow, cls.cyan, cls.magenta, cls.white]

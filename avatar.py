from PIL import Image


img_orig = Image.open("monro.jpg")
img_red, img_green, img_blue = img_orig.split()

img_red_left_area = (50, 0, 696, 522)
img_red_mid_area = (25, 0, 671, 522)
img_blue_right_area = (0, 0, 646, 522)
img_blue_mid_area = (25, 0, 671, 522)
img_green_mid_area = (25, 0, 671, 522)

img_red_left = img_red.crop(img_red_left_area)
img_red_mid = img_red.crop(img_red_mid_area)
img_blue_right = img_blue.crop(img_blue_right_area)
img_blue_mid = img_blue.crop(img_blue_mid_area)
img_green_mid = img_green.crop(img_green_mid_area)

red_pic_blend = Image.blend(img_red_mid,img_red_left, 0.5)
blue_pic_blend = Image.blend(img_blue_mid, img_blue_right, 0.5)
red_blue_blend = Image.blend(red_pic_blend, blue_pic_blend, 0.5)
rgb_sum_merged = Image.merge("RGB",(red_pic_blend, img_green_mid, blue_pic_blend))

rgb_sum_merged.save("Monro_filtered.jpg")

rgb_sum_merged.thumbnail((80, 70))
rgb_sum_merged.save("avatar.jpg")

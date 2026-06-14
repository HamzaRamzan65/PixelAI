from image_generator import ImageQueryProcessor

# size="1024x1024"    #  1024x1024, 1536x1024, 1024x1536
image_url = "https://ocr-tests-bucket.s3.amazonaws.com/profile/Image from iOS (4).jpg"    #     "https://ocr-tests-bucket.s3.us-east-2.amazonaws.com/profile%2Fpexels-photo-13472061.jpeg"       # "https://ocr-tests-bucket.s3.us-east-2.amazonaws.com/profile%2FFace_wash.png"
user_input = "generate the scene in which this product is in the hand of woman"


processor = ImageQueryProcessor()
analyzer_output = processor.query_analyzer(user_input=user_input, image_url=image_url)

prompt = analyzer_output["prompt"]
size = analyzer_output["size"]

if analyzer_output["image_generation"] == True and analyzer_output["new"] == False:
    output = processor.generate_image_with_scene(user_input=prompt, image_url=image_url, size=size)

elif analyzer_output["image_generation"] == True and analyzer_output["new"] == True:
    output = processor.new_image(user_input=prompt, size=size)

else:
    print("I only generate the image")   



                                                                                                    
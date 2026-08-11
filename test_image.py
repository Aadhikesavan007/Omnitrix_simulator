import pygame

pygame.init()

try:
    # Load images
    alien2 = pygame.image.load("images/alien2.jpg")
    alien3 = pygame.image.load("images/alien3.jpg")
    alien01 = pygame.image.load("images/alien01.jpg")
    omnitrix = pygame.image.load("images/omnitrix.png")

    print("SUCCESS!")
    print("alien2 :", alien2.get_size())
    print("alien3 :", alien3.get_size())
    print("alien01 :", alien01.get_size())
    print("Omnitrix :", omnitrix.get_size())

except Exception as e:
    print("ERROR:", e)

pygame.quit()
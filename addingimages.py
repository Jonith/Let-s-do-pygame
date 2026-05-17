import pygame
pygame.init()
screen_width = 500
screen_height = 500

screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Adding Images And BackgroundImage")

background_image = pygame.transform.scale(pygame.image.load("background.png").convert(),(screen_width, screen_height))

pengiun_image = pygame.transform.scale(pygame.image.load("hello penguin.png").convert_alpha(), (100, 100))

pengiun_rect= pengiun_image.get_rect(center=(screen_width//2, screen_height//2-30))

text=pygame.font.Font(None, 36).render("Hello World", True,pygame.Color('black'))
text_rect = text.get_rect(center=(screen_width//2, screen_height//2+100))

def gameloop():
    clock=pygame.time.Clock()
    Running=True
    while Running:
         for event in pygame.event.get():
             if event.type == pygame.QUIT:
                    Running=False
                    
         screen.blit(background_image, (0, 0))
         screen.blit(pengiun_image, pengiun_rect)
         screen.blit(text, text_rect)
         clock .tick(30)
         pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
     gameloop()
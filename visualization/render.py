from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FLIPPED = False
PALETTE = ('#0e1e32', '#f2f6fa', '#81a4c2', '#71efd5', '#ffcd83')
def render():
    font = ImageFont.load_default(size=23)
    title = ImageFont.load_default(size=31)
    frames = []
    for step in range(4):
        image = Image.new('RGB',(690,320),PALETTE[0])
        draw = ImageDraw.Draw(image)
        def label(x,y,value,color=1,face=font):
            draw.text((x,y),value,font=face,fill=PALETTE[color])
        if FLIPPED:
            label(28,20,'The flipped-game overlap budget',face=title)
            rows = [('First play A','00110'),('Outside reply B','11000'),('Constant B*','11111')]
            for i,(name,bits) in enumerate(rows):
                y = 88+54*i
                label(28,y+5,name)
                for j,bit in enumerate(bits):
                    highlight = (step == 1 and (i == 0 and j >= 2 or i == 1 and j <= 2)) or (step >= 2 and i == 2)
                    x = 241+49*j
                    draw.rounded_rectangle((x,y,x+42,y+39),6,outline=PALETTE[3 if highlight else 2],width=2)
                    label(x+13,y+5,bit,3 if highlight else 1)
            label(28,270,['Compare B with the opposite-bit constant.', 'The shared block 110 contributes e = 8.', 'Flipped odds: B = 1; constant B* = 31/17.', 'The noncandidate is strictly dominated.'][step],3)
        else:
            label(28,20,'Two borders, four equality edges',face=title)
            label(28,72,'W = 010010   |   n = 7   |   periods 3 and 5',2)
            x_positions = [80+101*i for i in range(6)]
            for left,right,depth,color,first_step in ((1,4,35,3,1),(2,5,56,3,1),(3,6,77,3,1),(1,6,107,4,2)):
                if step >= first_step:
                    xa,xb = x_positions[left-1],x_positions[right-1]
                    draw.line((xa,165,xa,165+depth,xb,165+depth,xb,165),fill=PALETTE[color],width=3)
            for j,(x,bit) in enumerate(zip(x_positions,'010010'),1):
                draw.rounded_rectangle((x-19,127,x+19,166),6,fill=PALETTE[0],outline=PALETTE[3],width=2)
                label(x-7,130,bit)
                label(x-6,100,str(j),2)
            label(28,285,['Each box is a labeled position of W.', 'Period 3 contributes three equality edges.', 'Period 5 adds one further equality edge.', 'Two components give 2 free bits: probability 1/16.'][step],3)
        frames.append(image)
    frames[0].save(HERE/'construction.gif',save_all=True,append_images=frames[1:],duration=[1400,1600,1800,2100],loop=0)

if __name__ == '__main__':
    render()

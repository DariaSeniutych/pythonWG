import matplotlib.pyplot as plt
import matplotlib.patches as patches

# цвета
body = "#5cc6e8"
outline = "#0077a4"

# cоздаём холст
fig, ax = plt.subplots(figsize=(7, 9))
ax.set_aspect('equal')
ax.axis('off')

# уши
ear_inner="#f36d6d"
ax.add_patch(patches.Ellipse((-1.0, 3.1), 1.0, 4.2, angle=12, facecolor=body, edgecolor=outline, linewidth=8))
ax.add_patch(patches.Ellipse((1.0, 3.1), 1.0, 4.2, angle=-12, facecolor=body, edgecolor=outline, linewidth=8))
# внутрення часть
ax.add_patch(patches.Ellipse((-1.0, 3.1), 0.6, 2.5, angle=12, facecolor=ear_inner, edgecolor='none'))
ax.add_patch(patches.Ellipse((1.0, 3.1), 0.6, 2.5, angle=-12, facecolor=ear_inner, edgecolor='none'))

# голова
ax.add_patch(patches.Circle((0, 0), 2.25, facecolor=body, edgecolor=outline, linewidth=8))

# глаза
ax.add_patch(patches.Ellipse((-0.6, 0.8), 1.0, 1.0, facecolor='white', edgecolor=outline, linewidth=6))
ax.add_patch(patches.Ellipse((0.6, 0.8), 1.0, 1.25, facecolor='white', edgecolor=outline, linewidth=6))
ax.add_patch(patches.Circle((-0.6, 0.8), 0.25, color='black'))
ax.add_patch(patches.Circle((0.6, 0.8), 0.25, color='black'))

# нос
nose_color = "#f36d6d"  # розовый, как у Кроша
nose_outline = "#d63031"
ax.add_patch(patches.Circle((0, 0.1), 0.22, facecolor=nose_color, edgecolor=nose_outline, linewidth=4))

# улыбочка
ax.add_patch(patches.Arc((0, -0.25), 1.7, 1.2, angle=0, theta1=215, theta2=325, color='black', linewidth=4))

''' 
# зубы
tooth_width = 0.22
tooth_height = 0.4
tooth_y = -0.85  # подняли ближе к улыбке

# левый
ax.add_patch(patches.Rectangle((-tooth_width - 0.05, tooth_y), tooth_width, tooth_height,
                               facecolor='white', edgecolor='white', linewidth=3))

# правый 
ax.add_patch(patches.Rectangle((0.05, tooth_y), tooth_width, tooth_height,
                               facecolor='white', edgecolor='white', linewidth=3))
'''

# руки и ноги
arm_leg_width = 1.4
arm_leg_height = 0.8

# левая рука / левая нога
ax.add_patch(patches.Ellipse((-2.0, -0.3), arm_leg_width, arm_leg_height, angle=20, facecolor=body, edgecolor=outline, linewidth=8))
ax.add_patch(patches.Ellipse((-0.8, -2.2), arm_leg_width, arm_leg_height, angle=10, facecolor=body, edgecolor=outline, linewidth=8))

# правая рука / правая нога
ax.add_patch(patches.Ellipse((2.0, -0.3), arm_leg_width, arm_leg_height, angle=-20, facecolor=body, edgecolor=outline, linewidth=8))
ax.add_patch(patches.Ellipse((0.8, -2.2), arm_leg_width, arm_leg_height, angle=-10, facecolor=body, edgecolor=outline, linewidth=8))

# тело морковки
carrot_color = "#ff6600"
carrot_outline = "#cc5200"
ax.add_patch(patches.Ellipse((-3.0, -0.6), 0.8, 3.0, facecolor=carrot_color, edgecolor=carrot_outline, linewidth=4))

stem_color = "#2ecc71"

ax.add_patch(patches.Ellipse((-3.0, 1.2), 0.4, 0.2, facecolor=stem_color, edgecolor='none'))
ax.add_patch(patches.Ellipse((-3.1, 1.5), 0.3, 1.2, angle=20, facecolor=stem_color, edgecolor='none'))
ax.add_patch(patches.Ellipse((-2.9, 1.5), 0.3, 1.2, angle=-20, facecolor=stem_color, edgecolor='none'))
ax.add_patch(patches.Ellipse((-3.0, 1.8), 0.2, 0.6, facecolor=stem_color, edgecolor='none'))

# зелёная ботва
# stem_color = "#2ecc71"
# ax.add_patch(patches.Ellipse((-3.03, 0.8), 0.4, 0.3, facecolor=stem_color, edgecolor='none'))
# ax.add_patch(patches.Ellipse((-3.15, 0.6), 0.2, 0.4, angle=30, facecolor=stem_color, edgecolor='none'))
# ax.add_patch(patches.Ellipse((3.15, 0.6), 0.2, 0.4, angle=-30, facecolor=stem_color, edgecolor='none'))

# настройка области
plt.xlim(-4, 4)
plt.ylim(-5, 7)
plt.show()
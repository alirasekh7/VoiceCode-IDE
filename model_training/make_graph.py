import matplotlib.pyplot as plt

steps = [0, 50, 100]
loss = [1.20, 0.74, 0.40] 

plt.figure(figsize=(8, 5))
plt.plot(steps, loss, marker='o', linestyle='-', color='#e74c3c', linewidth=2, markersize=8)

plt.title('Whisper AI Fine-Tuning: Training Loss (Pilot Run)', fontsize=14, fontweight='bold')
plt.xlabel('Training Steps', fontsize=12)
plt.ylabel('Loss', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.xticks(steps)

# Save the image
plt.savefig('loss_graph.png', dpi=300, bbox_inches='tight')
print(">>> Graph saved as loss_graph.png!")
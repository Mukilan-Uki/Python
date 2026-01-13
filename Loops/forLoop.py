# ForLoop
motorbike = ['honda', 'yamaha', 'suzuki', 'bajaj', 'BMW', 'TVS', 'hero'];
for i in motorbike:
    print(i);

# Print Letters
bird = "Peacock";
for i in bird:
    print(i);

# Break
print(motorbike);
for i in motorbike:
    if i == 'suzuki':
        break;
    print(i);

print();
print(motorbike);
for i in motorbike:
    if i == 'suzuki':
        continue;
    print(i);
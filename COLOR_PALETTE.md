# Purple Gradient Color Palette

This palette features a smooth transition from deep, rich purples to very light lavender and off-white tones, creating a modern, elegant, and soothing gradient style. It's ideal for minimalist designs, presentations, UI themes, and aesthetic backgrounds.

## Color Swatches

### Primary Colors
- **Dark Purple**: `#49225B`
  - A very dark, muted purple
  - Feels bold, deep, and dramatic
  - Good for headers, shadows, or contrast elements

- **Medium Violet**: `#6E3482`
  - A strong medium-dark violet
  - More vibrant than the first, yet still rich
  - Works well for highlight sections or accent blocks

- **Pastel Lavender**: `#A56ABD`
  - A soft pastel lavender tone
  - Calm, elegant, and feminine
  - Perfect for backgrounds or gentle section dividers

### Accent Colors
- **Dark Neon Purple**: `#7B18F4`
  - A vibrant, saturated purple
  - Creates visual interest and focus
  - Perfect for buttons, links, and interactive elements

- **Neon Purple**: `#9333EA`
  - A bright, energetic purple
  - Draws attention without being overwhelming
  - Ideal for primary actions and highlights

- **Light Neon Purple**: `#A86CF5`
  - A softer, more subtle purple
  - Provides gentle emphasis
  - Great for hover states and secondary actions

### Background Colors
- **Light Lavender**: `#E7DBEF`
  - A very light, washed lavender
  - Creates a clean, airy look
  - Suitable for large minimal backgrounds

- **Off-White Lavender**: `#F5EBFA`
  - A nearly white lavender-tint
  - Extremely soft and subtle
  - Ideal for elegant, light-themed layouts

## Implementation in Tailwind CSS

The color palette has been implemented in the Tailwind configuration with the following naming convention:

```js
primary: {
  dark: '#49225B',    // Very dark, muted purple
  DEFAULT: '#6E3482', // Strong medium-dark violet
  light: '#A56ABD',   // Soft pastel lavender
},
accent: {
  dark: '#7B18F4',     // Dark neon purple
  DEFAULT: '#9333EA',  // Neon purple
  light: '#A86CF5',    // Light neon purple
},
background: {
  light: '#E7DBEF',   // Very light, washed lavender
  DEFAULT: '#F5EBFA', // Nearly white lavender-tint
}
```

## Usage Examples

### Text Colors
- `text-primary-dark` - Dark Purple (#49225B)
- `text-primary` - Medium Violet (#6E3482)
- `text-primary-light` - Pastel Lavender (#A56ABD)
- `text-accent-dark` - Dark Neon Purple (#7B18F4)
- `text-accent` - Neon Purple (#9333EA)
- `text-accent-light` - Light Neon Purple (#A86CF5)

### Background Colors
- `bg-primary-dark` - Dark Purple (#49225B)
- `bg-primary` - Medium Violet (#6E3482)
- `bg-primary-light` - Pastel Lavender (#A56ABD)
- `bg-accent-dark` - Dark Neon Purple (#7B18F4)
- `bg-accent` - Neon Purple (#9333EA)
- `bg-accent-light` - Light Neon Purple (#A86CF5)
- `bg-background-light` - Light Lavender (#E7DBEF)
- `bg-background` - Off-White Lavender (#F5EBFA)

## Overall Feel

- Gradient flow from dark to ultra-light purple
- Looks modern, aesthetic, and visually relaxing
- Perfect for presentations, websites, posters, or app UI themes
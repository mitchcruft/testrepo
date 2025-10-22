# Modern Sidebar Component

A fully responsive, feature-rich sidebar component built with React and TypeScript.

## Features

- ✅ **Collapsible sidebar** with smooth animations
- ✅ **Nested menu items** with expand/collapse functionality
- ✅ **Active state highlighting** for selected items
- ✅ **Icon support** for all menu items
- ✅ **Responsive design** (mobile-friendly)
- ✅ **Customizable width and position** (left or right)
- ✅ **Dark theme** with modern styling
- ✅ **Smooth transitions** and hover effects
- ✅ **TypeScript support** with proper types

## Installation

```bash
npm install
```

## Development

To run the development server:

```bash
npm run dev
```

This will start the Vite dev server at `http://localhost:3000`.

## Build

To build for production:

```bash
npm run build
```

## Usage

### Basic Usage

```tsx
import { Sidebar, SidebarItem } from './components/Sidebar';

const items: SidebarItem[] = [
  {
    id: 'dashboard',
    label: 'Dashboard',
    icon: '📊',
    onClick: () => console.log('Dashboard clicked'),
  },
  {
    id: 'settings',
    label: 'Settings',
    icon: '⚙️',
    onClick: () => console.log('Settings clicked'),
  },
];

function App() {
  return (
    <Sidebar
      items={items}
      position="left"
      width={280}
      collapsedWidth={80}
    />
  );
}
```

### With Nested Items

```tsx
const items: SidebarItem[] = [
  {
    id: 'projects',
    label: 'Projects',
    icon: '📁',
    children: [
      {
        id: 'project-1',
        label: 'Project Alpha',
        icon: '🔵',
        onClick: () => console.log('Project Alpha clicked'),
      },
      {
        id: 'project-2',
        label: 'Project Beta',
        icon: '🟢',
        onClick: () => console.log('Project Beta clicked'),
      },
    ],
  },
];
```

### Controlled Collapse State

```tsx
const [collapsed, setCollapsed] = useState(false);

<Sidebar
  items={items}
  collapsed={collapsed}
  onToggle={setCollapsed}
/>
```

## Component API

### Sidebar Props

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| `items` | `SidebarItem[]` | **required** | Array of sidebar items to display |
| `collapsed` | `boolean` | `undefined` | Controlled collapse state |
| `onToggle` | `(collapsed: boolean) => void` | `undefined` | Callback when collapse state changes |
| `position` | `'left' \| 'right'` | `'left'` | Position of the sidebar |
| `width` | `number` | `280` | Width when expanded (in pixels) |
| `collapsedWidth` | `number` | `80` | Width when collapsed (in pixels) |

### SidebarItem Interface

```typescript
interface SidebarItem {
  id: string;              // Unique identifier
  label: string;           // Display text
  icon?: React.ReactNode;  // Icon element or emoji
  href?: string;           // Optional link URL
  onClick?: () => void;    // Click handler
  children?: SidebarItem[]; // Nested items
}
```

## Styling

The sidebar uses a dark theme by default. You can customize the colors by modifying `src/components/Sidebar.css`.

Key color variables used:
- Background: `#1e1e2e`
- Text: `#cdd6f4`
- Accent: `#89b4fa`
- Border: `#313244`

## File Structure

```
src/
├── components/
│   ├── Sidebar.tsx      # Main sidebar component
│   └── Sidebar.css      # Sidebar styles
├── App.tsx              # Demo application
├── App.css              # App styles
└── main.tsx             # Entry point
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT
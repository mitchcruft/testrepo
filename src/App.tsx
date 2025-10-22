import React, { useState } from 'react';
import { Sidebar, SidebarItem } from './components/Sidebar';
import './App.css';

const App: React.FC = () => {
  const [collapsed, setCollapsed] = useState(false);

  const sidebarItems: SidebarItem[] = [
    {
      id: 'dashboard',
      label: 'Dashboard',
      icon: '📊',
      onClick: () => console.log('Dashboard clicked'),
    },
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
        {
          id: 'project-3',
          label: 'Project Gamma',
          icon: '🟡',
          onClick: () => console.log('Project Gamma clicked'),
        },
      ],
    },
    {
      id: 'team',
      label: 'Team',
      icon: '👥',
      children: [
        {
          id: 'members',
          label: 'Members',
          icon: '👤',
          onClick: () => console.log('Members clicked'),
        },
        {
          id: 'roles',
          label: 'Roles',
          icon: '🎭',
          onClick: () => console.log('Roles clicked'),
        },
      ],
    },
    {
      id: 'analytics',
      label: 'Analytics',
      icon: '📈',
      onClick: () => console.log('Analytics clicked'),
    },
    {
      id: 'settings',
      label: 'Settings',
      icon: '⚙️',
      onClick: () => console.log('Settings clicked'),
    },
    {
      id: 'help',
      label: 'Help & Support',
      icon: '❓',
      onClick: () => console.log('Help clicked'),
    },
  ];

  return (
    <div className="app">
      <Sidebar
        items={sidebarItems}
        collapsed={collapsed}
        onToggle={setCollapsed}
        position="left"
        width={280}
        collapsedWidth={80}
      />
      <main className={`main-content ${collapsed ? 'sidebar-collapsed' : 'sidebar-expanded'}`}>
        <div className="content-container">
          <h1>Modern Sidebar Design</h1>
          <p>
            This is a fully functional, responsive sidebar component with the following features:
          </p>
          <ul>
            <li>✅ Collapsible sidebar with smooth animations</li>
            <li>✅ Nested menu items with expand/collapse functionality</li>
            <li>✅ Active state highlighting</li>
            <li>✅ Icon support for all menu items</li>
            <li>✅ Responsive design (mobile-friendly)</li>
            <li>✅ Customizable width and position</li>
            <li>✅ Dark theme with modern styling</li>
            <li>✅ Smooth transitions and hover effects</li>
            <li>✅ TypeScript support with proper types</li>
          </ul>
          <div className="demo-section">
            <h2>Try It Out</h2>
            <p>Click the toggle button in the sidebar to collapse/expand it.</p>
            <p>Click on menu items to see the active state.</p>
            <p>Click on items with children (like "Projects" or "Team") to expand nested menus.</p>
          </div>
        </div>
      </main>
    </div>
  );
};

export default App;

import React, { useState } from 'react';
import './Sidebar.css';

export interface SidebarItem {
  id: string;
  label: string;
  icon?: React.ReactNode;
  href?: string;
  onClick?: () => void;
  children?: SidebarItem[];
}

export interface SidebarProps {
  items: SidebarItem[];
  collapsed?: boolean;
  onToggle?: (collapsed: boolean) => void;
  position?: 'left' | 'right';
  width?: number;
  collapsedWidth?: number;
}

export const Sidebar: React.FC<SidebarProps> = ({
  items,
  collapsed: controlledCollapsed,
  onToggle,
  position = 'left',
  width = 280,
  collapsedWidth = 80,
}) => {
  const [internalCollapsed, setInternalCollapsed] = useState(false);
  const [expandedItems, setExpandedItems] = useState<Set<string>>(new Set());
  const [activeItem, setActiveItem] = useState<string | null>(null);

  const isCollapsed = controlledCollapsed !== undefined ? controlledCollapsed : internalCollapsed;

  const handleToggle = () => {
    const newCollapsed = !isCollapsed;
    setInternalCollapsed(newCollapsed);
    onToggle?.(newCollapsed);
  };

  const handleItemClick = (item: SidebarItem) => {
    if (item.children && item.children.length > 0) {
      setExpandedItems((prev) => {
        const next = new Set(prev);
        if (next.has(item.id)) {
          next.delete(item.id);
        } else {
          next.add(item.id);
        }
        return next;
      });
    } else {
      setActiveItem(item.id);
      item.onClick?.();
    }
  };

  const renderItem = (item: SidebarItem, level: number = 0): React.ReactNode => {
    const isExpanded = expandedItems.has(item.id);
    const isActive = activeItem === item.id;
    const hasChildren = item.children && item.children.length > 0;

    return (
      <div key={item.id} className="sidebar-item-wrapper">
        <button
          className={`sidebar-item ${isActive ? 'active' : ''} ${isCollapsed && level === 0 ? 'collapsed' : ''}`}
          style={{ paddingLeft: isCollapsed ? undefined : `${16 + level * 16}px` }}
          onClick={() => handleItemClick(item)}
          title={isCollapsed ? item.label : undefined}
        >
          {item.icon && <span className="sidebar-item-icon">{item.icon}</span>}
          {!isCollapsed && <span className="sidebar-item-label">{item.label}</span>}
          {!isCollapsed && hasChildren && (
            <span className={`sidebar-item-chevron ${isExpanded ? 'expanded' : ''}`}>
              ▼
            </span>
          )}
        </button>
        {!isCollapsed && hasChildren && isExpanded && (
          <div className="sidebar-children">
            {item.children?.map((child) => renderItem(child, level + 1))}
          </div>
        )}
      </div>
    );
  };

  return (
    <aside
      className={`sidebar ${isCollapsed ? 'collapsed' : 'expanded'} sidebar-${position}`}
      style={{ width: isCollapsed ? collapsedWidth : width }}
    >
      <div className="sidebar-header">
        <button className="sidebar-toggle" onClick={handleToggle} aria-label="Toggle sidebar">
          {isCollapsed ? '☰' : '✕'}
        </button>
      </div>
      <nav className="sidebar-content">
        {items.map((item) => renderItem(item))}
      </nav>
      <div className="sidebar-footer">
        {!isCollapsed && <span className="sidebar-footer-text">© 2025</span>}
      </div>
    </aside>
  );
};

export default Sidebar;

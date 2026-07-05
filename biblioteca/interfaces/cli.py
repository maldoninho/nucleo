import argparse
import json
from ..core.database import get_db, health
from ..core.config import Config
from ..core.backup import create_backup, list_backups, restore_backup
from ..core.export_import import export_memories, import_memories
from ..memory.memory_router import route_ingest, route_query, count_memories
from ..agent.knowledge_agent import ask


def main():
    parser = argparse.ArgumentParser(prog="biblioteca", description="CENTRAL KNOWLEDGE BRAIN")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("init", help="Initialize storage and database")
    sub.add_parser("status", help="Show system status")

    p_add = sub.add_parser("add", help="Add a memory")
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--content", required=True)
    p_add.add_argument("--type", dest="memory_type", default="workflow_note")
    p_add.add_argument("--summary", default="")
    p_add.add_argument("--project", dest="project_id", default="global")
    p_add.add_argument("--agent", dest="agent_id", default="")
    p_add.add_argument("--tags", default="")
    p_add.add_argument("--source", default="")
    p_add.add_argument("--source-type", dest="source_type", default="cli")
    p_add.add_argument("--confidence", type=float, default=0.5)
    p_add.add_argument("--reliability", type=float, default=0.5)

    p_search = sub.add_parser("search", help="Search memories")
    p_search.add_argument("query", nargs="?", default="")
    p_search.add_argument("--type", dest="memory_type", default=None)
    p_search.add_argument("--project", dest="project_id", default=None)
    p_search.add_argument("--agent", dest="agent_id", default=None)
    p_search.add_argument("--tags", default=None)
    p_search.add_argument("--status", default=None)
    p_search.add_argument("--source-type", dest="source_type", default=None)
    p_search.add_argument("--date-from", dest="date_from", default=None)
    p_search.add_argument("--date-to", dest="date_to", default=None)
    p_search.add_argument("--strategy", default="hybrid", choices=["keyword", "vector", "hybrid"])
    p_search.add_argument("--limit", type=int, default=20)

    p_list = sub.add_parser("list", help="List memories with filters")
    p_list.add_argument("--type", dest="memory_type", default=None)
    p_list.add_argument("--project", dest="project_id", default=None)
    p_list.add_argument("--agent", dest="agent_id", default=None)
    p_list.add_argument("--tags", default=None)
    p_list.add_argument("--status", default="active")
    p_list.add_argument("--limit", type=int, default=50)

    p_ask = sub.add_parser("ask", help="Ask the Knowledge Agent")
    p_ask.add_argument("question")
    p_ask.add_argument("--project", dest="project_id", default=None)
    p_ask.add_argument("--external", action="store_true", default=False)

    sub.add_parser("backup", help="Create a database backup")
    sub.add_parser("count", help="Count memories")

    p_backups = sub.add_parser("backups", help="List backups")
    p_restore = sub.add_parser("restore", help="Restore from backup")
    p_restore.add_argument("path", help="Path to backup file")

    p_export = sub.add_parser("export", help="Export memories to JSON")
    p_export.add_argument("--type", dest="memory_type", default=None)
    p_export.add_argument("--project", dest="project_id", default=None)
    p_export.add_argument("--status", default=None)
    p_export.add_argument("--output", default=None)

    p_import = sub.add_parser("import", help="Import memories from JSON")
    p_import.add_argument("path")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    if args.command == "init":
        Config.ensure_dirs()
        get_db()
        print("BIBLIOTECA initialized.")
        return

    if args.command == "status":
        print(json.dumps({"status": health(), "memories": count_memories()}, indent=2))
        return

    if args.command == "add":
        result = route_ingest({
            "title": args.title, "content": args.content,
            "memory_type": args.memory_type, "project_id": args.project_id,
            "agent_id": args.agent_id, "summary": args.summary,
            "tags": args.tags, "source": args.source,
            "source_type": args.source_type,
            "confidence_score": args.confidence,
            "reliability_score": args.reliability,
        })
        print(json.dumps(result, indent=2))
        return

    if args.command == "search":
        results = route_query(args.query, strategy=args.strategy,
                              project_id=args.project_id, memory_type=args.memory_type,
                              agent_id=args.agent_id, tags=args.tags,
                              status=args.status, source_type=args.source_type,
                              date_from=args.date_from, date_to=args.date_to,
                              limit=args.limit)
        print(json.dumps(results, indent=2, default=str))
        return

    if args.command == "list":
        results = route_query("", project_id=args.project_id,
                              memory_type=args.memory_type, agent_id=args.agent_id,
                              tags=args.tags, status=args.status, limit=args.limit)
        for r in results:
            print(f"#{r['id']} [{r['memory_type']}] {r['title']} ({r['project_id']})")
        print(f"\nTotal: {len(results)}")
        return

    if args.command == "ask":
        result = ask(args.question, project_id=args.project_id,
                     allow_external=args.external)
        print(result["answer"])
        if result["uncertain"]:
            print("\n[Uncertain - no strong evidence found]")
        if result["sources"]:
            print("\nSources:")
            for s in result["sources"]:
                print(f"  {s}")
        return

    if args.command == "backup":
        path = create_backup()
        print(f"Backup created: {path}")
        return

    if args.command == "backups":
        for b in list_backups():
            print(f"{b.name} ({b.stat().st_size / 1024:.0f} KB)")
        return

    if args.command == "restore":
        path = restore_backup(args.path)
        print(f"Restored from backup. Database: {path}")
        return

    if args.command == "export":
        path = export_memories(memory_type=args.memory_type,
                               project_id=args.project_id,
                               status=args.status, output=args.output)
        print(f"Exported to: {path}")
        return

    if args.command == "import":
        result = import_memories(args.path)
        print(json.dumps(result, indent=2))
        return

    if args.command == "count":
        print(json.dumps(count_memories(), indent=2))
        return


if __name__ == "__main__":
    main()

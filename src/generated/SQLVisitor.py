# Generated from SQL.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .SQLParser import SQLParser
else:
    from SQLParser import SQLParser

# This class defines a complete generic visitor for a parse tree produced by SQLParser.

class SQLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by SQLParser#programa.
    def visitPrograma(self, ctx:SQLParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#sentencia.
    def visitSentencia(self, ctx:SQLParser.SentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#selectStatement.
    def visitSelectStatement(self, ctx:SQLParser.SelectStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#withClause.
    def visitWithClause(self, ctx:SQLParser.WithClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#cteDefinition.
    def visitCteDefinition(self, ctx:SQLParser.CteDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#querySpecification.
    def visitQuerySpecification(self, ctx:SQLParser.QuerySpecificationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#setOperator.
    def visitSetOperator(self, ctx:SQLParser.SetOperatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#selectList.
    def visitSelectList(self, ctx:SQLParser.SelectListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#itemTodasColumnas.
    def visitItemTodasColumnas(self, ctx:SQLParser.ItemTodasColumnasContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#itemExpresion.
    def visitItemExpresion(self, ctx:SQLParser.ItemExpresionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#alias.
    def visitAlias(self, ctx:SQLParser.AliasContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#fromClause.
    def visitFromClause(self, ctx:SQLParser.FromClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tableSource.
    def visitTableSource(self, ctx:SQLParser.TableSourceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tablaSimple.
    def visitTablaSimple(self, ctx:SQLParser.TablaSimpleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tablaSubconsulta.
    def visitTablaSubconsulta(self, ctx:SQLParser.TablaSubconsultaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tableName.
    def visitTableName(self, ctx:SQLParser.TableNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#joinPart.
    def visitJoinPart(self, ctx:SQLParser.JoinPartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#whereClause.
    def visitWhereClause(self, ctx:SQLParser.WhereClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#groupByClause.
    def visitGroupByClause(self, ctx:SQLParser.GroupByClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#havingClause.
    def visitHavingClause(self, ctx:SQLParser.HavingClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#orderByClause.
    def visitOrderByClause(self, ctx:SQLParser.OrderByClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#orderItem.
    def visitOrderItem(self, ctx:SQLParser.OrderItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#limitOffsetClause.
    def visitLimitOffsetClause(self, ctx:SQLParser.LimitOffsetClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#columnaLista.
    def visitColumnaLista(self, ctx:SQLParser.ColumnaListaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#insertStatement.
    def visitInsertStatement(self, ctx:SQLParser.InsertStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#valueList.
    def visitValueList(self, ctx:SQLParser.ValueListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#updateStatement.
    def visitUpdateStatement(self, ctx:SQLParser.UpdateStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#asignacion.
    def visitAsignacion(self, ctx:SQLParser.AsignacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#deleteStatement.
    def visitDeleteStatement(self, ctx:SQLParser.DeleteStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#declareStatement.
    def visitDeclareStatement(self, ctx:SQLParser.DeclareStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tipoDato.
    def visitTipoDato(self, ctx:SQLParser.TipoDatoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#grantStatement.
    def visitGrantStatement(self, ctx:SQLParser.GrantStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#revokeStatement.
    def visitRevokeStatement(self, ctx:SQLParser.RevokeStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#denyStatement.
    def visitDenyStatement(self, ctx:SQLParser.DenyStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#privilegio.
    def visitPrivilegio(self, ctx:SQLParser.PrivilegioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createStatement.
    def visitCreateStatement(self, ctx:SQLParser.CreateStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createTableStatement.
    def visitCreateTableStatement(self, ctx:SQLParser.CreateTableStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tableElement.
    def visitTableElement(self, ctx:SQLParser.TableElementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#columnDefinition.
    def visitColumnDefinition(self, ctx:SQLParser.ColumnDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#columnConstraint.
    def visitColumnConstraint(self, ctx:SQLParser.ColumnConstraintContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#tableConstraint.
    def visitTableConstraint(self, ctx:SQLParser.TableConstraintContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createViewStatement.
    def visitCreateViewStatement(self, ctx:SQLParser.CreateViewStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createIndexStatement.
    def visitCreateIndexStatement(self, ctx:SQLParser.CreateIndexStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createDatabaseStatement.
    def visitCreateDatabaseStatement(self, ctx:SQLParser.CreateDatabaseStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createSchemaStatement.
    def visitCreateSchemaStatement(self, ctx:SQLParser.CreateSchemaStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createProcedureStatement.
    def visitCreateProcedureStatement(self, ctx:SQLParser.CreateProcedureStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createFunctionStatement.
    def visitCreateFunctionStatement(self, ctx:SQLParser.CreateFunctionStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#parametro.
    def visitParametro(self, ctx:SQLParser.ParametroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createTriggerStatement.
    def visitCreateTriggerStatement(self, ctx:SQLParser.CreateTriggerStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createSequenceStatement.
    def visitCreateSequenceStatement(self, ctx:SQLParser.CreateSequenceStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#createTypeStatement.
    def visitCreateTypeStatement(self, ctx:SQLParser.CreateTypeStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#alterStatement.
    def visitAlterStatement(self, ctx:SQLParser.AlterStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#alterAction.
    def visitAlterAction(self, ctx:SQLParser.AlterActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#dropStatement.
    def visitDropStatement(self, ctx:SQLParser.DropStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#truncateStatement.
    def visitTruncateStatement(self, ctx:SQLParser.TruncateStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#renameStatement.
    def visitRenameStatement(self, ctx:SQLParser.RenameStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#beginStatement.
    def visitBeginStatement(self, ctx:SQLParser.BeginStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#commitStatement.
    def visitCommitStatement(self, ctx:SQLParser.CommitStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#rollbackStatement.
    def visitRollbackStatement(self, ctx:SQLParser.RollbackStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#savepointStatement.
    def visitSavepointStatement(self, ctx:SQLParser.SavepointStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprCase.
    def visitExprCase(self, ctx:SQLParser.ExprCaseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprColumna.
    def visitExprColumna(self, ctx:SQLParser.ExprColumnaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprNot.
    def visitExprNot(self, ctx:SQLParser.ExprNotContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprIsNull.
    def visitExprIsNull(self, ctx:SQLParser.ExprIsNullContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprAddSub.
    def visitExprAddSub(self, ctx:SQLParser.ExprAddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprLike.
    def visitExprLike(self, ctx:SQLParser.ExprLikeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprComparacion.
    def visitExprComparacion(self, ctx:SQLParser.ExprComparacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprLiteral.
    def visitExprLiteral(self, ctx:SQLParser.ExprLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprParen.
    def visitExprParen(self, ctx:SQLParser.ExprParenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprOr.
    def visitExprOr(self, ctx:SQLParser.ExprOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprExists.
    def visitExprExists(self, ctx:SQLParser.ExprExistsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprILike.
    def visitExprILike(self, ctx:SQLParser.ExprILikeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprIn.
    def visitExprIn(self, ctx:SQLParser.ExprInContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprSubquery.
    def visitExprSubquery(self, ctx:SQLParser.ExprSubqueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprConcat.
    def visitExprConcat(self, ctx:SQLParser.ExprConcatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprAnd.
    def visitExprAnd(self, ctx:SQLParser.ExprAndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprFuncion.
    def visitExprFuncion(self, ctx:SQLParser.ExprFuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprUnario.
    def visitExprUnario(self, ctx:SQLParser.ExprUnarioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprMulDiv.
    def visitExprMulDiv(self, ctx:SQLParser.ExprMulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#exprBetween.
    def visitExprBetween(self, ctx:SQLParser.ExprBetweenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#caseExpression.
    def visitCaseExpression(self, ctx:SQLParser.CaseExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#functionCall.
    def visitFunctionCall(self, ctx:SQLParser.FunctionCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#nombreFuncion.
    def visitNombreFuncion(self, ctx:SQLParser.NombreFuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#argumentos.
    def visitArgumentos(self, ctx:SQLParser.ArgumentosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#overClause.
    def visitOverClause(self, ctx:SQLParser.OverClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#columnaReferencia.
    def visitColumnaReferencia(self, ctx:SQLParser.ColumnaReferenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SQLParser#literal.
    def visitLiteral(self, ctx:SQLParser.LiteralContext):
        return self.visitChildren(ctx)



del SQLParser

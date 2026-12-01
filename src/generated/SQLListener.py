# Generated from SQL.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .SQLParser import SQLParser
else:
    from SQLParser import SQLParser

# This class defines a complete listener for a parse tree produced by SQLParser.
class SQLListener(ParseTreeListener):

    # Enter a parse tree produced by SQLParser#programa.
    def enterPrograma(self, ctx:SQLParser.ProgramaContext):
        pass

    # Exit a parse tree produced by SQLParser#programa.
    def exitPrograma(self, ctx:SQLParser.ProgramaContext):
        pass


    # Enter a parse tree produced by SQLParser#sentencia.
    def enterSentencia(self, ctx:SQLParser.SentenciaContext):
        pass

    # Exit a parse tree produced by SQLParser#sentencia.
    def exitSentencia(self, ctx:SQLParser.SentenciaContext):
        pass


    # Enter a parse tree produced by SQLParser#selectStatement.
    def enterSelectStatement(self, ctx:SQLParser.SelectStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#selectStatement.
    def exitSelectStatement(self, ctx:SQLParser.SelectStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#withClause.
    def enterWithClause(self, ctx:SQLParser.WithClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#withClause.
    def exitWithClause(self, ctx:SQLParser.WithClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#cteDefinition.
    def enterCteDefinition(self, ctx:SQLParser.CteDefinitionContext):
        pass

    # Exit a parse tree produced by SQLParser#cteDefinition.
    def exitCteDefinition(self, ctx:SQLParser.CteDefinitionContext):
        pass


    # Enter a parse tree produced by SQLParser#querySpecification.
    def enterQuerySpecification(self, ctx:SQLParser.QuerySpecificationContext):
        pass

    # Exit a parse tree produced by SQLParser#querySpecification.
    def exitQuerySpecification(self, ctx:SQLParser.QuerySpecificationContext):
        pass


    # Enter a parse tree produced by SQLParser#setOperator.
    def enterSetOperator(self, ctx:SQLParser.SetOperatorContext):
        pass

    # Exit a parse tree produced by SQLParser#setOperator.
    def exitSetOperator(self, ctx:SQLParser.SetOperatorContext):
        pass


    # Enter a parse tree produced by SQLParser#selectList.
    def enterSelectList(self, ctx:SQLParser.SelectListContext):
        pass

    # Exit a parse tree produced by SQLParser#selectList.
    def exitSelectList(self, ctx:SQLParser.SelectListContext):
        pass


    # Enter a parse tree produced by SQLParser#itemTodasColumnas.
    def enterItemTodasColumnas(self, ctx:SQLParser.ItemTodasColumnasContext):
        pass

    # Exit a parse tree produced by SQLParser#itemTodasColumnas.
    def exitItemTodasColumnas(self, ctx:SQLParser.ItemTodasColumnasContext):
        pass


    # Enter a parse tree produced by SQLParser#itemExpresion.
    def enterItemExpresion(self, ctx:SQLParser.ItemExpresionContext):
        pass

    # Exit a parse tree produced by SQLParser#itemExpresion.
    def exitItemExpresion(self, ctx:SQLParser.ItemExpresionContext):
        pass


    # Enter a parse tree produced by SQLParser#alias.
    def enterAlias(self, ctx:SQLParser.AliasContext):
        pass

    # Exit a parse tree produced by SQLParser#alias.
    def exitAlias(self, ctx:SQLParser.AliasContext):
        pass


    # Enter a parse tree produced by SQLParser#fromClause.
    def enterFromClause(self, ctx:SQLParser.FromClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#fromClause.
    def exitFromClause(self, ctx:SQLParser.FromClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#tableSource.
    def enterTableSource(self, ctx:SQLParser.TableSourceContext):
        pass

    # Exit a parse tree produced by SQLParser#tableSource.
    def exitTableSource(self, ctx:SQLParser.TableSourceContext):
        pass


    # Enter a parse tree produced by SQLParser#tablaSimple.
    def enterTablaSimple(self, ctx:SQLParser.TablaSimpleContext):
        pass

    # Exit a parse tree produced by SQLParser#tablaSimple.
    def exitTablaSimple(self, ctx:SQLParser.TablaSimpleContext):
        pass


    # Enter a parse tree produced by SQLParser#tablaSubconsulta.
    def enterTablaSubconsulta(self, ctx:SQLParser.TablaSubconsultaContext):
        pass

    # Exit a parse tree produced by SQLParser#tablaSubconsulta.
    def exitTablaSubconsulta(self, ctx:SQLParser.TablaSubconsultaContext):
        pass


    # Enter a parse tree produced by SQLParser#tableName.
    def enterTableName(self, ctx:SQLParser.TableNameContext):
        pass

    # Exit a parse tree produced by SQLParser#tableName.
    def exitTableName(self, ctx:SQLParser.TableNameContext):
        pass


    # Enter a parse tree produced by SQLParser#joinPart.
    def enterJoinPart(self, ctx:SQLParser.JoinPartContext):
        pass

    # Exit a parse tree produced by SQLParser#joinPart.
    def exitJoinPart(self, ctx:SQLParser.JoinPartContext):
        pass


    # Enter a parse tree produced by SQLParser#whereClause.
    def enterWhereClause(self, ctx:SQLParser.WhereClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#whereClause.
    def exitWhereClause(self, ctx:SQLParser.WhereClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#groupByClause.
    def enterGroupByClause(self, ctx:SQLParser.GroupByClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#groupByClause.
    def exitGroupByClause(self, ctx:SQLParser.GroupByClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#havingClause.
    def enterHavingClause(self, ctx:SQLParser.HavingClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#havingClause.
    def exitHavingClause(self, ctx:SQLParser.HavingClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#orderByClause.
    def enterOrderByClause(self, ctx:SQLParser.OrderByClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#orderByClause.
    def exitOrderByClause(self, ctx:SQLParser.OrderByClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#orderItem.
    def enterOrderItem(self, ctx:SQLParser.OrderItemContext):
        pass

    # Exit a parse tree produced by SQLParser#orderItem.
    def exitOrderItem(self, ctx:SQLParser.OrderItemContext):
        pass


    # Enter a parse tree produced by SQLParser#limitOffsetClause.
    def enterLimitOffsetClause(self, ctx:SQLParser.LimitOffsetClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#limitOffsetClause.
    def exitLimitOffsetClause(self, ctx:SQLParser.LimitOffsetClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#columnaLista.
    def enterColumnaLista(self, ctx:SQLParser.ColumnaListaContext):
        pass

    # Exit a parse tree produced by SQLParser#columnaLista.
    def exitColumnaLista(self, ctx:SQLParser.ColumnaListaContext):
        pass


    # Enter a parse tree produced by SQLParser#insertStatement.
    def enterInsertStatement(self, ctx:SQLParser.InsertStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#insertStatement.
    def exitInsertStatement(self, ctx:SQLParser.InsertStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#valueList.
    def enterValueList(self, ctx:SQLParser.ValueListContext):
        pass

    # Exit a parse tree produced by SQLParser#valueList.
    def exitValueList(self, ctx:SQLParser.ValueListContext):
        pass


    # Enter a parse tree produced by SQLParser#updateStatement.
    def enterUpdateStatement(self, ctx:SQLParser.UpdateStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#updateStatement.
    def exitUpdateStatement(self, ctx:SQLParser.UpdateStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#asignacion.
    def enterAsignacion(self, ctx:SQLParser.AsignacionContext):
        pass

    # Exit a parse tree produced by SQLParser#asignacion.
    def exitAsignacion(self, ctx:SQLParser.AsignacionContext):
        pass


    # Enter a parse tree produced by SQLParser#deleteStatement.
    def enterDeleteStatement(self, ctx:SQLParser.DeleteStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#deleteStatement.
    def exitDeleteStatement(self, ctx:SQLParser.DeleteStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#declareStatement.
    def enterDeclareStatement(self, ctx:SQLParser.DeclareStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#declareStatement.
    def exitDeclareStatement(self, ctx:SQLParser.DeclareStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#tipoDato.
    def enterTipoDato(self, ctx:SQLParser.TipoDatoContext):
        pass

    # Exit a parse tree produced by SQLParser#tipoDato.
    def exitTipoDato(self, ctx:SQLParser.TipoDatoContext):
        pass


    # Enter a parse tree produced by SQLParser#grantStatement.
    def enterGrantStatement(self, ctx:SQLParser.GrantStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#grantStatement.
    def exitGrantStatement(self, ctx:SQLParser.GrantStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#revokeStatement.
    def enterRevokeStatement(self, ctx:SQLParser.RevokeStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#revokeStatement.
    def exitRevokeStatement(self, ctx:SQLParser.RevokeStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#denyStatement.
    def enterDenyStatement(self, ctx:SQLParser.DenyStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#denyStatement.
    def exitDenyStatement(self, ctx:SQLParser.DenyStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#privilegio.
    def enterPrivilegio(self, ctx:SQLParser.PrivilegioContext):
        pass

    # Exit a parse tree produced by SQLParser#privilegio.
    def exitPrivilegio(self, ctx:SQLParser.PrivilegioContext):
        pass


    # Enter a parse tree produced by SQLParser#createStatement.
    def enterCreateStatement(self, ctx:SQLParser.CreateStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createStatement.
    def exitCreateStatement(self, ctx:SQLParser.CreateStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createTableStatement.
    def enterCreateTableStatement(self, ctx:SQLParser.CreateTableStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createTableStatement.
    def exitCreateTableStatement(self, ctx:SQLParser.CreateTableStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#tableElement.
    def enterTableElement(self, ctx:SQLParser.TableElementContext):
        pass

    # Exit a parse tree produced by SQLParser#tableElement.
    def exitTableElement(self, ctx:SQLParser.TableElementContext):
        pass


    # Enter a parse tree produced by SQLParser#columnDefinition.
    def enterColumnDefinition(self, ctx:SQLParser.ColumnDefinitionContext):
        pass

    # Exit a parse tree produced by SQLParser#columnDefinition.
    def exitColumnDefinition(self, ctx:SQLParser.ColumnDefinitionContext):
        pass


    # Enter a parse tree produced by SQLParser#columnConstraint.
    def enterColumnConstraint(self, ctx:SQLParser.ColumnConstraintContext):
        pass

    # Exit a parse tree produced by SQLParser#columnConstraint.
    def exitColumnConstraint(self, ctx:SQLParser.ColumnConstraintContext):
        pass


    # Enter a parse tree produced by SQLParser#tableConstraint.
    def enterTableConstraint(self, ctx:SQLParser.TableConstraintContext):
        pass

    # Exit a parse tree produced by SQLParser#tableConstraint.
    def exitTableConstraint(self, ctx:SQLParser.TableConstraintContext):
        pass


    # Enter a parse tree produced by SQLParser#createViewStatement.
    def enterCreateViewStatement(self, ctx:SQLParser.CreateViewStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createViewStatement.
    def exitCreateViewStatement(self, ctx:SQLParser.CreateViewStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createIndexStatement.
    def enterCreateIndexStatement(self, ctx:SQLParser.CreateIndexStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createIndexStatement.
    def exitCreateIndexStatement(self, ctx:SQLParser.CreateIndexStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createDatabaseStatement.
    def enterCreateDatabaseStatement(self, ctx:SQLParser.CreateDatabaseStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createDatabaseStatement.
    def exitCreateDatabaseStatement(self, ctx:SQLParser.CreateDatabaseStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createSchemaStatement.
    def enterCreateSchemaStatement(self, ctx:SQLParser.CreateSchemaStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createSchemaStatement.
    def exitCreateSchemaStatement(self, ctx:SQLParser.CreateSchemaStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createProcedureStatement.
    def enterCreateProcedureStatement(self, ctx:SQLParser.CreateProcedureStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createProcedureStatement.
    def exitCreateProcedureStatement(self, ctx:SQLParser.CreateProcedureStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createFunctionStatement.
    def enterCreateFunctionStatement(self, ctx:SQLParser.CreateFunctionStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createFunctionStatement.
    def exitCreateFunctionStatement(self, ctx:SQLParser.CreateFunctionStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#parametro.
    def enterParametro(self, ctx:SQLParser.ParametroContext):
        pass

    # Exit a parse tree produced by SQLParser#parametro.
    def exitParametro(self, ctx:SQLParser.ParametroContext):
        pass


    # Enter a parse tree produced by SQLParser#createTriggerStatement.
    def enterCreateTriggerStatement(self, ctx:SQLParser.CreateTriggerStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createTriggerStatement.
    def exitCreateTriggerStatement(self, ctx:SQLParser.CreateTriggerStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createSequenceStatement.
    def enterCreateSequenceStatement(self, ctx:SQLParser.CreateSequenceStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createSequenceStatement.
    def exitCreateSequenceStatement(self, ctx:SQLParser.CreateSequenceStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#createTypeStatement.
    def enterCreateTypeStatement(self, ctx:SQLParser.CreateTypeStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#createTypeStatement.
    def exitCreateTypeStatement(self, ctx:SQLParser.CreateTypeStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#alterStatement.
    def enterAlterStatement(self, ctx:SQLParser.AlterStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#alterStatement.
    def exitAlterStatement(self, ctx:SQLParser.AlterStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#alterAction.
    def enterAlterAction(self, ctx:SQLParser.AlterActionContext):
        pass

    # Exit a parse tree produced by SQLParser#alterAction.
    def exitAlterAction(self, ctx:SQLParser.AlterActionContext):
        pass


    # Enter a parse tree produced by SQLParser#dropStatement.
    def enterDropStatement(self, ctx:SQLParser.DropStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#dropStatement.
    def exitDropStatement(self, ctx:SQLParser.DropStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#truncateStatement.
    def enterTruncateStatement(self, ctx:SQLParser.TruncateStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#truncateStatement.
    def exitTruncateStatement(self, ctx:SQLParser.TruncateStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#renameStatement.
    def enterRenameStatement(self, ctx:SQLParser.RenameStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#renameStatement.
    def exitRenameStatement(self, ctx:SQLParser.RenameStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#beginStatement.
    def enterBeginStatement(self, ctx:SQLParser.BeginStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#beginStatement.
    def exitBeginStatement(self, ctx:SQLParser.BeginStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#commitStatement.
    def enterCommitStatement(self, ctx:SQLParser.CommitStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#commitStatement.
    def exitCommitStatement(self, ctx:SQLParser.CommitStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#rollbackStatement.
    def enterRollbackStatement(self, ctx:SQLParser.RollbackStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#rollbackStatement.
    def exitRollbackStatement(self, ctx:SQLParser.RollbackStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#savepointStatement.
    def enterSavepointStatement(self, ctx:SQLParser.SavepointStatementContext):
        pass

    # Exit a parse tree produced by SQLParser#savepointStatement.
    def exitSavepointStatement(self, ctx:SQLParser.SavepointStatementContext):
        pass


    # Enter a parse tree produced by SQLParser#exprCase.
    def enterExprCase(self, ctx:SQLParser.ExprCaseContext):
        pass

    # Exit a parse tree produced by SQLParser#exprCase.
    def exitExprCase(self, ctx:SQLParser.ExprCaseContext):
        pass


    # Enter a parse tree produced by SQLParser#exprColumna.
    def enterExprColumna(self, ctx:SQLParser.ExprColumnaContext):
        pass

    # Exit a parse tree produced by SQLParser#exprColumna.
    def exitExprColumna(self, ctx:SQLParser.ExprColumnaContext):
        pass


    # Enter a parse tree produced by SQLParser#exprNot.
    def enterExprNot(self, ctx:SQLParser.ExprNotContext):
        pass

    # Exit a parse tree produced by SQLParser#exprNot.
    def exitExprNot(self, ctx:SQLParser.ExprNotContext):
        pass


    # Enter a parse tree produced by SQLParser#exprIsNull.
    def enterExprIsNull(self, ctx:SQLParser.ExprIsNullContext):
        pass

    # Exit a parse tree produced by SQLParser#exprIsNull.
    def exitExprIsNull(self, ctx:SQLParser.ExprIsNullContext):
        pass


    # Enter a parse tree produced by SQLParser#exprAddSub.
    def enterExprAddSub(self, ctx:SQLParser.ExprAddSubContext):
        pass

    # Exit a parse tree produced by SQLParser#exprAddSub.
    def exitExprAddSub(self, ctx:SQLParser.ExprAddSubContext):
        pass


    # Enter a parse tree produced by SQLParser#exprLike.
    def enterExprLike(self, ctx:SQLParser.ExprLikeContext):
        pass

    # Exit a parse tree produced by SQLParser#exprLike.
    def exitExprLike(self, ctx:SQLParser.ExprLikeContext):
        pass


    # Enter a parse tree produced by SQLParser#exprComparacion.
    def enterExprComparacion(self, ctx:SQLParser.ExprComparacionContext):
        pass

    # Exit a parse tree produced by SQLParser#exprComparacion.
    def exitExprComparacion(self, ctx:SQLParser.ExprComparacionContext):
        pass


    # Enter a parse tree produced by SQLParser#exprLiteral.
    def enterExprLiteral(self, ctx:SQLParser.ExprLiteralContext):
        pass

    # Exit a parse tree produced by SQLParser#exprLiteral.
    def exitExprLiteral(self, ctx:SQLParser.ExprLiteralContext):
        pass


    # Enter a parse tree produced by SQLParser#exprParen.
    def enterExprParen(self, ctx:SQLParser.ExprParenContext):
        pass

    # Exit a parse tree produced by SQLParser#exprParen.
    def exitExprParen(self, ctx:SQLParser.ExprParenContext):
        pass


    # Enter a parse tree produced by SQLParser#exprOr.
    def enterExprOr(self, ctx:SQLParser.ExprOrContext):
        pass

    # Exit a parse tree produced by SQLParser#exprOr.
    def exitExprOr(self, ctx:SQLParser.ExprOrContext):
        pass


    # Enter a parse tree produced by SQLParser#exprExists.
    def enterExprExists(self, ctx:SQLParser.ExprExistsContext):
        pass

    # Exit a parse tree produced by SQLParser#exprExists.
    def exitExprExists(self, ctx:SQLParser.ExprExistsContext):
        pass


    # Enter a parse tree produced by SQLParser#exprILike.
    def enterExprILike(self, ctx:SQLParser.ExprILikeContext):
        pass

    # Exit a parse tree produced by SQLParser#exprILike.
    def exitExprILike(self, ctx:SQLParser.ExprILikeContext):
        pass


    # Enter a parse tree produced by SQLParser#exprIn.
    def enterExprIn(self, ctx:SQLParser.ExprInContext):
        pass

    # Exit a parse tree produced by SQLParser#exprIn.
    def exitExprIn(self, ctx:SQLParser.ExprInContext):
        pass


    # Enter a parse tree produced by SQLParser#exprSubquery.
    def enterExprSubquery(self, ctx:SQLParser.ExprSubqueryContext):
        pass

    # Exit a parse tree produced by SQLParser#exprSubquery.
    def exitExprSubquery(self, ctx:SQLParser.ExprSubqueryContext):
        pass


    # Enter a parse tree produced by SQLParser#exprConcat.
    def enterExprConcat(self, ctx:SQLParser.ExprConcatContext):
        pass

    # Exit a parse tree produced by SQLParser#exprConcat.
    def exitExprConcat(self, ctx:SQLParser.ExprConcatContext):
        pass


    # Enter a parse tree produced by SQLParser#exprAnd.
    def enterExprAnd(self, ctx:SQLParser.ExprAndContext):
        pass

    # Exit a parse tree produced by SQLParser#exprAnd.
    def exitExprAnd(self, ctx:SQLParser.ExprAndContext):
        pass


    # Enter a parse tree produced by SQLParser#exprFuncion.
    def enterExprFuncion(self, ctx:SQLParser.ExprFuncionContext):
        pass

    # Exit a parse tree produced by SQLParser#exprFuncion.
    def exitExprFuncion(self, ctx:SQLParser.ExprFuncionContext):
        pass


    # Enter a parse tree produced by SQLParser#exprUnario.
    def enterExprUnario(self, ctx:SQLParser.ExprUnarioContext):
        pass

    # Exit a parse tree produced by SQLParser#exprUnario.
    def exitExprUnario(self, ctx:SQLParser.ExprUnarioContext):
        pass


    # Enter a parse tree produced by SQLParser#exprMulDiv.
    def enterExprMulDiv(self, ctx:SQLParser.ExprMulDivContext):
        pass

    # Exit a parse tree produced by SQLParser#exprMulDiv.
    def exitExprMulDiv(self, ctx:SQLParser.ExprMulDivContext):
        pass


    # Enter a parse tree produced by SQLParser#exprBetween.
    def enterExprBetween(self, ctx:SQLParser.ExprBetweenContext):
        pass

    # Exit a parse tree produced by SQLParser#exprBetween.
    def exitExprBetween(self, ctx:SQLParser.ExprBetweenContext):
        pass


    # Enter a parse tree produced by SQLParser#caseExpression.
    def enterCaseExpression(self, ctx:SQLParser.CaseExpressionContext):
        pass

    # Exit a parse tree produced by SQLParser#caseExpression.
    def exitCaseExpression(self, ctx:SQLParser.CaseExpressionContext):
        pass


    # Enter a parse tree produced by SQLParser#functionCall.
    def enterFunctionCall(self, ctx:SQLParser.FunctionCallContext):
        pass

    # Exit a parse tree produced by SQLParser#functionCall.
    def exitFunctionCall(self, ctx:SQLParser.FunctionCallContext):
        pass


    # Enter a parse tree produced by SQLParser#nombreFuncion.
    def enterNombreFuncion(self, ctx:SQLParser.NombreFuncionContext):
        pass

    # Exit a parse tree produced by SQLParser#nombreFuncion.
    def exitNombreFuncion(self, ctx:SQLParser.NombreFuncionContext):
        pass


    # Enter a parse tree produced by SQLParser#argumentos.
    def enterArgumentos(self, ctx:SQLParser.ArgumentosContext):
        pass

    # Exit a parse tree produced by SQLParser#argumentos.
    def exitArgumentos(self, ctx:SQLParser.ArgumentosContext):
        pass


    # Enter a parse tree produced by SQLParser#overClause.
    def enterOverClause(self, ctx:SQLParser.OverClauseContext):
        pass

    # Exit a parse tree produced by SQLParser#overClause.
    def exitOverClause(self, ctx:SQLParser.OverClauseContext):
        pass


    # Enter a parse tree produced by SQLParser#columnaReferencia.
    def enterColumnaReferencia(self, ctx:SQLParser.ColumnaReferenciaContext):
        pass

    # Exit a parse tree produced by SQLParser#columnaReferencia.
    def exitColumnaReferencia(self, ctx:SQLParser.ColumnaReferenciaContext):
        pass


    # Enter a parse tree produced by SQLParser#literal.
    def enterLiteral(self, ctx:SQLParser.LiteralContext):
        pass

    # Exit a parse tree produced by SQLParser#literal.
    def exitLiteral(self, ctx:SQLParser.LiteralContext):
        pass



del SQLParser
import { gql } from "apollo-server";
import userTypeDefs from "./modules/user/typeDefs";

// Root Query and Mutation so that individual modules can `extend type ...`
const baseTypeDefs = gql/* GraphQL */ `
  type Query
  type Mutation
`;

export default [baseTypeDefs, userTypeDefs];
